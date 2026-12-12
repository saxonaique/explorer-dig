"""Plan B-003: independent-seed validation of the periodic gain response."""
from __future__ import annotations
import argparse, json, math
import numpy as np

SEEDS = tuple(range(101, 121))
PERIODS = (30, 40, 50, 60, 70, 80, 90, 100, 120)
AMPLITUDES = (0.15, 0.30, 0.45)
CHECKPOINTS = (100, 200, 400, 800, 1280)
BITS = np.left_shift(np.uint32(1), np.arange(16, dtype=np.uint32))

def geometry(pos):
    delta = pos[None, :, :] - pos[:, None, :]
    delta -= np.round(delta)
    d = np.sqrt(np.sum(delta * delta, axis=2))
    np.fill_diagonal(d, np.inf)
    return delta, d

def components(pos, radius=0.04):
    _, d = geometry(pos)
    adjacency = d < radius
    labels = np.full(40, -1, dtype=int)
    sizes, cid = [], 0
    for start in range(40):
        if labels[start] >= 0:
            continue
        stack, size = [start], 0
        labels[start] = cid
        while stack:
            x = stack.pop()
            size += 1
            for y in np.flatnonzero(adjacency[x]):
                if labels[y] < 0:
                    labels[y] = cid
                    stack.append(int(y))
        sizes.append(size)
        cid += 1
    return labels, sizes

def spatial_step(pos, move_rng, interaction_rng):
    delta, d = geometry(pos)
    near, rep = d < 0.15, d < 0.04
    weights = (np.where(near, np.exp(-d / 0.075), 0.0)
               - np.where(rep, 5.0 * np.exp(-d / 0.02), 0.0))
    force = np.sum(delta * weights[:, :, None], axis=1)
    force /= 1.0 + np.linalg.norm(force, axis=1)[:, None]
    pos[:] = (pos + 0.004 * force
              + move_rng.normal(0.0, 0.002, pos.shape)) % 1.0
    _, d = geometry(pos)
    pairs = np.argwhere(np.triu(d < 0.13, 1))
    if not len(pairs):
        return []
    chosen = interaction_rng.choice(len(pairs), size=min(2, len(pairs)), replace=False)
    events = []
    for k in chosen:
        i, j = map(int, pairs[k])
        receiver = i if interaction_rng.random() < 0.5 else j
        events.append((i, j, receiver))
    return events

def build_schedule(seed):
    init = np.random.default_rng(seed)
    pos = init.random((40, 2))
    states = init.integers(0, 65536, 40, dtype=np.uint32)
    move_rng = np.random.default_rng(seed + 2000003)
    interaction_rng = np.random.default_rng(seed + 1000003)
    for _ in range(400):
        for i, j, receiver in spatial_step(pos, move_rng, interaction_rng):
            states[receiver] = states[i] ^ states[j]
    labels, sizes = components(pos)
    largest = max(sizes)
    target = min(i for i in range(40) if sizes[labels[i]] == largest)
    group = np.flatnonzero(labels == labels[target])
    external = np.array([i for i in range(40) if i not in set(group)])
    gain_rng = np.random.default_rng(seed + 4000003)
    schedule = []
    for _ in range(1280):
        events = []
        for i, j, receiver in spatial_step(pos, move_rng, interaction_rng):
            events.append((i, j, receiver, gain_rng.random(16)))
        schedule.append(events)
    return states.copy(), int(target), group, external, schedule

def run_paired(seed_data, mode, period=None, amplitude=0.30):
    initial, target, group, external, schedule = seed_data
    control, intervention = initial.copy(), initial.copy()
    intervention[target] ^= np.uint32(0b11)
    snapshots = {}
    for step, events in enumerate(schedule, 1):
        gain = 0.35 if mode == "constant" else float(np.clip(
            0.35 + amplitude * math.sin(2.0 * math.pi * step / period), 0.0, 1.0))
        for i, j, receiver, uniforms in events:
            mask = int(np.sum((uniforms < gain) * BITS))
            xor_c = int(control[i]) ^ int(control[j])
            old_c = int(control[receiver])
            xor_i = int(intervention[i]) ^ int(intervention[j])
            old_i = int(intervention[receiver])
            control[receiver] = old_c ^ ((old_c ^ xor_c) & mask)
            intervention[receiver] = old_i ^ ((old_i ^ xor_i) & mask)
        if step in CHECKPOINTS:
            h = np.array([(int(control[i]) ^ int(intervention[i])).bit_count()
                          for i in range(40)])
            snapshots[str(step)] = {
                "total_diff_bits": int(h.sum()),
                "group_mean_hamming": float(np.mean(h[group])),
                "external_mean_hamming": float(np.mean(h[external])),
                "affected_fraction": float(np.mean(h > 0)),
            }
    return snapshots

def run_experiment():
    schedules = {seed: build_schedule(seed) for seed in SEEDS}
    conditions = [("constant_035", "constant", None, 0.0)]
    conditions += [
        (f"a{amp:.2f}_p{period}", "periodic", period, amp)
        for amp in AMPLITUDES for period in PERIODS
    ]
    output = {
        "seeds": list(SEEDS), "pre_steps": 400, "post_steps": 1280,
        "population": 40, "bits_per_cell": 16,
        "initial_perturbation_bits": 2, "constant_gain": 0.35,
        "amplitudes": list(AMPLITUDES), "periods": list(PERIODS),
        "conditions": {},
    }
    for key, mode, period, amplitude in conditions:
        rows = []
        for seed in SEEDS:
            data = schedules[seed]
            rows.append({
                "seed": seed, "group_size": int(len(data[2])),
                "snapshots": run_paired(data, mode, period, amplitude),
            })
        finals = [row["snapshots"]["1280"]["total_diff_bits"] for row in rows]
        output["conditions"][key] = {
            "mean_final": float(np.mean(finals)),
            "range_final": [int(min(finals)), int(max(finals))],
            "per_seed": rows,
        }
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run_experiment(), indent=2 if args.pretty else None))
