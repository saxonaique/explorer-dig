"""Plan A: XOR vs a context-dependent nonlinear transformation."""
from __future__ import annotations
import argparse, json, math
import numpy as np

SEEDS = (3, 7, 21, 42, 99, 2024, 11, 17, 31, 55)
RULES = ("xor", "ctx_local", "ctx_random", "ctx_frozen")

def metrics(states, positions):
    n = len(states)
    pair_h = [(int(states[i]) ^ int(states[j])).bit_count()
              for i in range(n) for j in range(i + 1, n)]
    delta = positions[None, :, :] - positions[:, None, :]
    delta -= np.round(delta)
    distances = np.sqrt(np.sum(delta * delta, axis=2))
    np.fill_diagonal(distances, np.inf)
    near = np.argwhere(np.triu(distances < 0.13, 1))
    far = np.argwhere(np.triu(distances >= 0.13, 1))
    near_h = [(int(states[i]) ^ int(states[j])).bit_count() for i, j in near]
    far_h = [(int(states[i]) ^ int(states[j])).bit_count() for i, j in far]
    ent = []
    for bit in range(16):
        p = np.mean([(int(x) >> bit) & 1 for x in states])
        ent.append(0.0 if p in (0.0, 1.0)
                   else -p * math.log2(p) - (1-p) * math.log2(1-p))
    return {
        "unique_states": int(len(set(map(int, states)))),
        "mean_pair_hamming": float(np.mean(pair_h)),
        "neighbor_hamming": float(np.mean(near_h)) if near_h else None,
        "distant_hamming": float(np.mean(far_h)) if far_h else None,
        "mean_bit_entropy": float(np.mean(ent)),
    }

def run_seed(seed, rule, steps=1200, context_radius=0.13):
    n = 40
    init_rng = np.random.default_rng(seed)
    pos = init_rng.random((n, 2))
    states = init_rng.integers(0, 65536, size=n, dtype=np.uint32)
    initial_states = states.copy()
    move_rng = np.random.default_rng(seed + 2000003)
    info_rng = np.random.default_rng(seed + 1000003)
    context_rng = np.random.default_rng(seed + 3000003)
    updates = np.zeros(n, dtype=int)
    flips = 0
    snapshots = {}

    def geometry():
        delta = pos[None, :, :] - pos[:, None, :]
        delta -= np.round(delta)
        d = np.sqrt(np.sum(delta * delta, axis=2))
        np.fill_diagonal(d, np.inf)
        return delta, d

    for step in range(1, steps + 1):
        delta, d = geometry()
        near = d < 0.15
        rep = d < 0.04
        weights = (np.where(near, np.exp(-d / 0.075), 0.0)
                   - np.where(rep, 5.0 * np.exp(-d / 0.02), 0.0))
        force = np.sum(delta * weights[:, :, None], axis=1)
        force /= 1.0 + np.linalg.norm(force, axis=1)[:, None]
        pos[:] = (pos + 0.004 * force
                  + move_rng.normal(0.0, 0.002, pos.shape)) % 1.0

        _, d = geometry()
        pairs = np.argwhere(np.triu(d < 0.13, 1))
        if len(pairs):
            chosen = info_rng.choice(len(pairs), size=min(2, len(pairs)),
                                     replace=False)
            for pair_idx in chosen:
                i, j = map(int, pairs[pair_idx])
                target = i if info_rng.random() < 0.5 else j
                old = int(states[target])
                if rule == "xor":
                    new = int(states[i]) ^ int(states[j])
                else:
                    if rule in ("ctx_local", "ctx_frozen"):
                        midpoint = (pos[i] + 0.5 * (
                            (pos[j] - pos[i]) - np.round(pos[j] - pos[i])
                        )) % 1.0
                        dv = pos - midpoint
                        dv -= np.round(dv)
                        dm = np.sqrt(np.sum(dv * dv, axis=1))
                        ns = [k for k in range(n)
                              if k not in (i, j) and dm[k] < context_radius]
                        source = ([int(states[k]) for k in ns]
                                  if rule == "ctx_local"
                                  else [int(initial_states[k]) for k in ns])
                    elif rule == "ctx_random":
                        choices = [k for k in range(n) if k not in (i, j)]
                        k = int(context_rng.choice(choices))
                        source = [int(states[k])]
                    else:
                        raise ValueError("unknown rule: " + rule)

                    ctx = 0
                    if source:
                        for bit in range(16):
                            ones = sum((x >> bit) & 1 for x in source)
                            if 2 * ones > len(source):
                                ctx |= 1 << bit
                            elif 2 * ones == len(source) and ((old >> bit) & 1):
                                ctx |= 1 << bit
                    else:
                        ctx = old
                    a, b = int(states[i]), int(states[j])
                    new = (a & b) | (a & ctx) | (b & ctx)

                states[target] = new
                updates[target] += 1
                flips += (old ^ new).bit_count()

        if step in (100, 300, 600, 900, 1200):
            snapshots[str(step)] = metrics(states, pos)

    final = metrics(states, pos)
    final.update({
        "changed_cells": int(np.sum(updates > 0)),
        "updates_per_cell_mean": float(np.mean(updates)),
        "total_bit_flips": int(flips),
        "snapshots": snapshots,
    })
    return final, pos

def run_experiment(steps=1200):
    per_seed = {rule: [] for rule in RULES}
    position_checks = []
    for seed in SEEDS:
        positions = {}
        for rule in RULES:
            result, positions[rule] = run_seed(seed, rule, steps)
            per_seed[rule].append({"seed": seed, **result})
        position_checks.append(all(np.array_equal(positions["xor"], positions[r])
                                   for r in RULES))
    keys = ("unique_states", "mean_pair_hamming", "neighbor_hamming",
            "distant_hamming", "mean_bit_entropy", "changed_cells",
            "updates_per_cell_mean", "total_bit_flips")
    means, ranges = {}, {}
    for rule in RULES:
        means[rule], ranges[rule] = {}, {}
        for key in keys:
            vals = [x[key] for x in per_seed[rule] if x[key] is not None]
            means[rule][key] = float(np.mean(vals))
            ranges[rule][key] = [float(np.min(vals)), float(np.max(vals))]
        means[rule]["snapshots"] = {}
        for step in ("100", "300", "600", "900", "1200"):
            means[rule]["snapshots"][step] = {
                key: float(np.mean([x["snapshots"][step][key]
                                    for x in per_seed[rule]]))
                for key in ("unique_states", "mean_pair_hamming",
                            "mean_bit_entropy")
            }
    return {
        "seeds": list(SEEDS), "steps": steps, "population": 40,
        "state_bits": 16,
        "position_trajectories_identical_across_rules_per_seed": position_checks,
        "all_position_checks_pass": all(position_checks),
        "means": means, "ranges": ranges, "per_seed": per_seed,
    }

def run_radius_sweep(steps=1200):
    radii = (0.04, 0.06, 0.10, 0.13, 0.18, 0.25, 0.35, 0.50)
    results = {}
    keys = ("unique_states", "mean_pair_hamming", "neighbor_hamming",
            "distant_hamming", "mean_bit_entropy", "total_bit_flips")
    for radius in radii:
        rows = []
        for seed in SEEDS:
            result, _ = run_seed(seed, "ctx_local", steps, context_radius=radius)
            rows.append({"seed": seed, **result})
        results[str(radius)] = {
            "means": {key: float(np.mean([row[key] for row in rows]))
                      for key in keys},
            "ranges": {key: [float(np.min([row[key] for row in rows])),
                             float(np.max([row[key] for row in rows]))]
                       for key in keys},
            "per_seed": rows,
        }
    return {"seeds": list(SEEDS), "steps": steps, "radii": list(radii),
            "context_radius_sweep": results}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=1200)
    parser.add_argument("--pretty", action="store_true")
    parser.add_argument("--radius-sweep", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run_radius_sweep(args.steps) if args.radius_sweep else run_experiment(args.steps),
                     indent=2 if args.pretty else None))
