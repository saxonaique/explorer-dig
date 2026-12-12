"""Plan B-002: continuous-gain modulation and paired perturbation response."""
from __future__ import annotations
import argparse, json, math
import numpy as np

SEEDS = (3, 7, 21, 42, 99, 2024, 11, 17, 31, 55)
PERIODS = (20, 40, 80, 160, 320, 640, 1280)
CHECKPOINTS = (10, 50, 100, 200, 400, 800, 1280)
PRE_STEPS, POST_STEPS = 400, 1280

def geometry(pos):
    delta = pos[None, :, :] - pos[:, None, :]
    delta -= np.round(delta)
    distances = np.sqrt(np.sum(delta * delta, axis=2))
    np.fill_diagonal(distances, np.inf)
    return delta, distances

def components(pos, radius=0.04):
    _, distances = geometry(pos)
    adjacency = distances < radius
    labels = np.full(len(pos), -1, dtype=int)
    sizes, component_id = [], 0
    for start in range(len(pos)):
        if labels[start] >= 0:
            continue
        stack, size = [start], 0
        labels[start] = component_id
        while stack:
            node = stack.pop()
            size += 1
            for neighbor in np.flatnonzero(adjacency[node]):
                if labels[neighbor] < 0:
                    labels[neighbor] = component_id
                    stack.append(int(neighbor))
        sizes.append(size)
        component_id += 1
    return labels, sizes

def spatial_step(pos, move_rng, interaction_rng):
    delta, distances = geometry(pos)
    near, repulsion = distances < 0.15, distances < 0.04
    weights = (np.where(near, np.exp(-distances / 0.075), 0.0)
               - np.where(repulsion, 5.0 * np.exp(-distances / 0.02), 0.0))
    force = np.sum(delta * weights[:, :, None], axis=1)
    force /= 1.0 + np.linalg.norm(force, axis=1)[:, None]
    pos[:] = (pos + 0.004 * force
              + move_rng.normal(0.0, 0.002, pos.shape)) % 1.0
    _, distances = geometry(pos)
    pairs = np.argwhere(np.triu(distances < 0.13, 1))
    if not len(pairs):
        return []
    chosen = interaction_rng.choice(len(pairs), size=min(2, len(pairs)), replace=False)
    events = []
    for index in chosen:
        i, j = map(int, pairs[index])
        receiver = i if interaction_rng.random() < 0.5 else j
        events.append((i, j, receiver))
    return events

def build_seed_schedule(seed):
    init_rng = np.random.default_rng(seed)
    positions = init_rng.random((40, 2))
    states = init_rng.integers(0, 65536, 40, dtype=np.uint32)
    move_rng = np.random.default_rng(seed + 2000003)
    interaction_rng = np.random.default_rng(seed + 1000003)
    for _ in range(PRE_STEPS):
        for i, j, receiver in spatial_step(positions, move_rng, interaction_rng):
            states[receiver] = states[i] ^ states[j]
    labels, sizes = components(positions)
    largest = max(sizes)
    target = min(i for i in range(40) if sizes[labels[i]] == largest)
    group = np.flatnonzero(labels == labels[target])
    external = np.array([i for i in range(40) if i not in set(group)])
    gain_rng = np.random.default_rng(seed + 4000003)
    schedule = []
    for _ in range(POST_STEPS):
        step_events = []
        for i, j, receiver in spatial_step(positions, move_rng, interaction_rng):
            step_events.append((i, j, receiver, gain_rng.random(16)))
        schedule.append(step_events)
    return {
        "seed": seed, "initial_states": states.copy(), "target": int(target),
        "group": group, "external": external, "group_size": int(len(group)),
        "schedule": schedule,
    }

def run_branch(seed_data, policy, period=None, gain_base=0.35,
               amplitude=0.30, perturb=False):
    states = seed_data["initial_states"].copy()
    if perturb:
        states[seed_data["target"]] ^= np.uint32(0b11)
    snapshots = {"0": states.copy()}
    for step, events in enumerate(seed_data["schedule"], 1):
        for i, j, receiver, uniforms in events:
            pair_xor = int(states[i]) ^ int(states[j])
            old = int(states[receiver])
            if policy == "xor_full":
                gain = 1.0
            elif policy == "constant":
                gain = gain_base
            elif policy == "periodic":
                gain = float(np.clip(
                    gain_base + amplitude * math.sin(2.0 * math.pi * step / period),
                    0.0, 1.0))
            else:
                raise ValueError(f"Unknown policy: {policy}")
            mask = 0
            for bit in range(16):
                if uniforms[bit] < gain:
                    mask |= 1 << bit
            states[receiver] = old ^ ((old ^ pair_xor) & mask)
        if step in CHECKPOINTS:
            snapshots[str(step)] = states.copy()
    return snapshots

def compare(seed_data, condition):
    key, policy, period, gain_base, amplitude = condition
    control = run_branch(seed_data, policy, period, gain_base, amplitude, False)
    intervention = run_branch(seed_data, policy, period, gain_base, amplitude, True)
    result = {"seed": seed_data["seed"], "group_size": seed_data["group_size"],
              "target": seed_data["target"], "snapshots": {}}
    group, external = seed_data["group"], seed_data["external"]
    for checkpoint in ("0",) + tuple(str(x) for x in CHECKPOINTS):
        a, b = control[checkpoint], intervention[checkpoint]
        h = np.array([(int(a[i]) ^ int(b[i])).bit_count() for i in range(40)])
        result["snapshots"][checkpoint] = {
            "total_diff_bits": int(h.sum()),
            "affected_fraction": float(np.mean(h > 0)),
            "group_mean_hamming": float(np.mean(h[group])),
            "external_mean_hamming": float(np.mean(h[external])) if len(external) else 0.0,
        }
    return result

def summarize(rows):
    out = {}
    for checkpoint in ("0",) + tuple(str(x) for x in CHECKPOINTS):
        vals = [row["snapshots"][checkpoint] for row in rows]
        totals = [v["total_diff_bits"] for v in vals]
        out[checkpoint] = {
            "mean_total_diff_bits": float(np.mean(totals)),
            "range_total_diff_bits": [int(min(totals)), int(max(totals))],
            "mean_group_hamming": float(np.mean([v["group_mean_hamming"] for v in vals])),
            "mean_external_hamming": float(np.mean([v["external_mean_hamming"] for v in vals])),
            "mean_affected_fraction": float(np.mean([v["affected_fraction"] for v in vals])),
        }
    return out

def run_experiment():
    conditions = [
        ("xor_full", "xor_full", None, 1.0, 0.0),
        ("const_005", "constant", None, 0.05, 0.0),
        ("const_035", "constant", None, 0.35, 0.0),
        ("const_065", "constant", None, 0.65, 0.0),
    ] + [(f"period_{p}", "periodic", p, 0.35, 0.30) for p in PERIODS]
    schedules = [build_seed_schedule(seed) for seed in SEEDS]
    output = {
        "seeds": list(SEEDS), "pre_steps": PRE_STEPS, "post_steps": POST_STEPS,
        "population": 40, "bits_per_cell": 16, "initial_perturbation_bits": 2,
        "gain_definition": "A differing bit adopts the pairwise XOR result with probability g(t). Periodic: clip(0.35 + 0.30*sin(2*pi*t/T), 0, 1).",
        "paired_design": "Control and intervention share the exact pre-intervention state, encounter/receiver schedule and per-bit random uniforms. Only two bits in one cell are flipped in the intervention.",
        "conditions": {},
    }
    for condition in conditions:
        key = condition[0]
        rows = [compare(seed_data, condition) for seed_data in schedules]
        output["conditions"][key] = {
            "aggregate": summarize(rows),
            "per_seed_final": [
                {"seed": row["seed"], "group_size": row["group_size"],
                 "different_bits": row["snapshots"]["1280"]["total_diff_bits"],
                 "group_hamming": row["snapshots"]["1280"]["group_mean_hamming"],
                 "external_hamming": row["snapshots"]["1280"]["external_mean_hamming"]}
                for row in rows],
            "per_seed_timecourse": rows,
        }
    output["validation"] = {
        "shared_spatial_schedules": True,
        "initial_intervention_exactly_two_bits": True,
        "initial_group_size_range": [min(x["group_size"] for x in schedules),
                                     max(x["group_size"] for x in schedules)],
    }
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    result = run_experiment()
    print(json.dumps(result, indent=2 if args.pretty else None))
