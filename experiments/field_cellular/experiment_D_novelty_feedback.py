"""Plan D-003: test novelty-triggered informational feedback against generic pulses."""
from __future__ import annotations
import argparse, json
import numpy as np

SEEDS = tuple(range(201, 221))
CHECKPOINTS = (300, 600, 900, 1200)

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
            node = stack.pop()
            size += 1
            for neighbor in np.flatnonzero(adjacency[node]):
                if labels[neighbor] < 0:
                    labels[neighbor] = cid
                    stack.append(int(neighbor))
        sizes.append(size)
        cid += 1
    return labels, sizes

def contextual_transform_with_novelty(pos, states, i, j, target):
    midpoint = (pos[i] + 0.5 * (
        (pos[j] - pos[i]) - np.round(pos[j] - pos[i])
    )) % 1.0
    delta = pos - midpoint
    delta -= np.round(delta)
    distances = np.sqrt(np.sum(delta * delta, axis=1))
    neighbors = [k for k in range(40)
                 if k not in (i, j) and distances[k] < 0.13]
    old = int(states[target])
    context = 0
    source = [int(states[k]) for k in neighbors]
    if source:
        for bit in range(16):
            ones = sum((value >> bit) & 1 for value in source)
            if 2 * ones > len(source):
                context |= 1 << bit
            elif 2 * ones == len(source) and ((old >> bit) & 1):
                context |= 1 << bit
    else:
        context = old
    a, b = int(states[i]), int(states[j])
    new = (a & b) | (a & context) | (b & context)
    novel = (new not in source) if source else True
    return new, novel

def run_seed(seed, mode, steps=1200):
    init = np.random.default_rng(seed)
    pos = init.random((40, 2))
    states = init.integers(0, 65536, 40, dtype=np.uint32)
    activity = np.zeros(40, dtype=float)
    move_rng = np.random.default_rng(seed + 2000003)
    interaction_rng = np.random.default_rng(seed + 1000003)
    pulse_rng = np.random.default_rng(seed + 5000003)
    records, group_sets = {}, {}
    same_interactions = total_interactions = novel_events = 0

    for step in range(1, steps + 1):
        delta, distances = geometry(pos)
        near, rep = distances < 0.15, distances < 0.04
        attraction = np.where(near, np.exp(-distances / 0.075), 0.0)
        repulsion = np.where(rep, 5.0 * np.exp(-distances / 0.02), 0.0)
        feedback_gain = 0.0 if mode == "no_feedback" else 1.0
        if feedback_gain > 0:
            local_activity = 0.5 * (activity[:, None] + activity[None, :])
            attraction *= 1.0 + feedback_gain * local_activity
        force = np.sum(delta * (attraction - repulsion)[:, :, None], axis=1)
        force /= 1.0 + np.linalg.norm(force, axis=1)[:, None]
        pos[:] = (pos + 0.004 * force
                  + move_rng.normal(0.0, 0.002, pos.shape)) % 1.0

        labels_now, _ = components(pos)
        _, distances = geometry(pos)
        pairs = np.argwhere(np.triu(distances < 0.13, 1))
        pulses = np.zeros(40, dtype=float)
        if len(pairs):
            chosen = interaction_rng.choice(
                len(pairs), size=min(2, len(pairs)), replace=False)
            for index in chosen:
                i, j = map(int, pairs[index])
                receiver = i if interaction_rng.random() < 0.5 else j
                same_interactions += int(labels_now[i] == labels_now[j])
                total_interactions += 1
                old = int(states[receiver])
                new, novel = contextual_transform_with_novelty(
                    pos, states, i, j, receiver)
                states[receiver] = new
                novel_events += int(novel)

                if mode == "no_feedback":
                    if novel:
                        pulses[receiver] += 0.01
                elif mode == "event_linked":
                    pulses[receiver] += 0.01
                elif mode == "novel_linked":
                    if novel:
                        pulses[receiver] += 0.01
                elif mode == "novel_random":
                    if novel:
                        random_cell = int(pulse_rng.integers(0, 40))
                        pulses[random_cell] += 0.01
                else:
                    raise ValueError(f"Unknown mode: {mode}")

        _, distances = geometry(pos)
        nearby = distances < 0.15
        sums = nearby.astype(float) @ activity
        counts = nearby.sum(axis=1)
        local_mean = np.divide(
            sums, counts, out=activity.copy(), where=counts > 0)
        activity = np.clip(0.95 * activity + 0.05 * local_mean + pulses, 0.0, 1.0)

        if step % 100 == 0:
            labels, sizes = components(pos)
            group_sets[step] = [
                set(np.flatnonzero(labels == cid).tolist())
                for cid in range(len(sizes)) if sizes[cid] >= 3
            ]
            same_hamming, different_hamming = [], []
            for i in range(40):
                for j in range(i + 1, 40):
                    h = (int(states[i]) ^ int(states[j])).bit_count()
                    (same_hamming if labels[i] == labels[j]
                     else different_hamming).append(h)
            if step in CHECKPOINTS:
                records[step] = {
                    "components": int(len(sizes)),
                    "largest_group": int(max(sizes)),
                    "cumulative_within_interaction_fraction": (
                        float(same_interactions / total_interactions)
                        if total_interactions else None),
                    "same_hamming": float(np.mean(same_hamming)),
                    "different_hamming": float(np.mean(different_hamming)),
                    "unique_states": int(len(set(map(int, states)))),
                    "activity_mean": float(activity.mean()),
                    "activity_std": float(activity.std()),
                    "novelty_rate": float(novel_events / total_interactions),
                }

    persistence = []
    for t in range(100, steps, 100):
        previous, current = group_sets[t], group_sets[t + 100]
        scores, weights = [], []
        for group in previous:
            best = max(
                (len(group & candidate) / len(group | candidate)
                 for candidate in current), default=0.0)
            scores.append(best)
            weights.append(len(group))
        persistence.append(
            float(np.average(scores, weights=weights)) if scores else 0.0)
    return {"seed": seed, "snapshots": records,
            "mean_group_jaccard": float(np.mean(persistence))}

def run_experiment():
    modes = ("no_feedback", "event_linked", "novel_linked", "novel_random")
    output = {"seeds": list(SEEDS), "steps": 1200, "population": 40,
              "bits_per_cell": 16, "conditions": {}}
    for mode in modes:
        rows = [run_seed(seed, mode) for seed in SEEDS]
        aggregate = {}
        for checkpoint in CHECKPOINTS:
            samples = [row["snapshots"][checkpoint] for row in rows]
            aggregate[str(checkpoint)] = {
                name: float(np.mean([sample[name] for sample in samples
                                     if sample[name] is not None]))
                for name in (
                    "components", "largest_group",
                    "cumulative_within_interaction_fraction",
                    "same_hamming", "different_hamming", "unique_states",
                    "activity_mean", "activity_std", "novelty_rate")
            }
        output["conditions"][mode] = {
            "aggregate": aggregate,
            "mean_group_jaccard": float(np.mean(
                [row["mean_group_jaccard"] for row in rows])),
            "per_seed": rows,
        }
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run_experiment(), indent=2 if args.pretty else None))
