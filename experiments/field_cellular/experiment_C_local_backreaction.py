"""Plan C-001: local informational activity feeds back into spatial attraction."""
from __future__ import annotations
import argparse, json
import numpy as np

SEEDS = (3, 7, 21, 42, 99, 2024, 11, 17, 31, 55)
GAINS = (0.0, 0.5, 1.0, 2.0, 5.0)
CHECKPOINTS = (100, 300, 600, 900, 1200)
PULSE = 0.02
DECAY = 0.95
DIFFUSION = 0.05

def geometry(pos):
    delta = pos[None, :, :] - pos[:, None, :]
    delta -= np.round(delta)
    distances = np.sqrt(np.sum(delta * delta, axis=2))
    np.fill_diagonal(distances, np.inf)
    return delta, distances

def components(pos, radius=0.04):
    _, d = geometry(pos)
    adjacency = d < radius
    labels = np.full(len(pos), -1, dtype=int)
    sizes, cid = [], 0
    for start in range(len(pos)):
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

def run_seed(seed, feedback_gain, steps=1200):
    init = np.random.default_rng(seed)
    pos = init.random((40, 2))
    states = init.integers(0, 65536, 40, dtype=np.uint32)
    activity = np.zeros(40, dtype=float)
    move_rng = np.random.default_rng(seed + 2000003)
    interaction_rng = np.random.default_rng(seed + 1000003)
    records, total_interactions = {}, 0

    for step in range(1, steps + 1):
        delta, distances = geometry(pos)
        near, rep = distances < 0.15, distances < 0.04
        attraction = np.where(near, np.exp(-distances / 0.075), 0.0)
        repulsion = np.where(rep, 5.0 * np.exp(-distances / 0.02), 0.0)
        if feedback_gain > 0:
            local_activity = 0.5 * (activity[:, None] + activity[None, :])
            attraction *= 1.0 + feedback_gain * local_activity
        force = np.sum(delta * (attraction - repulsion)[:, :, None], axis=1)
        force /= 1.0 + np.linalg.norm(force, axis=1)[:, None]
        pos[:] = (pos + 0.004 * force
                  + move_rng.normal(0.0, 0.002, pos.shape)) % 1.0

        _, distances = geometry(pos)
        pairs = np.argwhere(np.triu(distances < 0.13, 1))
        pulses = np.zeros(40, dtype=float)
        if len(pairs):
            chosen = interaction_rng.choice(
                len(pairs), size=min(2, len(pairs)), replace=False)
            for index in chosen:
                i, j = map(int, pairs[index])
                target = i if interaction_rng.random() < 0.5 else j
                old = int(states[target])
                new = int(states[i]) ^ int(states[j])
                changed_bits = (old ^ new).bit_count()
                states[target] = new
                pulses[target] += PULSE * changed_bits / 16.0
                total_interactions += 1

        _, distances = geometry(pos)
        nearby = distances < 0.15
        neighbor_sum = nearby.astype(float) @ activity
        neighbor_count = nearby.sum(axis=1)
        local_mean = np.divide(
            neighbor_sum, neighbor_count,
            out=activity.copy(), where=neighbor_count > 0)
        activity = np.clip(
            DECAY * activity + DIFFUSION * local_mean + pulses, 0.0, 1.0)

        if step in CHECKPOINTS:
            labels, sizes = components(pos)
            encounter_pairs = np.argwhere(np.triu(distances < 0.13, 1))
            same_component = sum(
                labels[i] == labels[j] for i, j in encounter_pairs)
            same_hamming, different_hamming = [], []
            for i in range(40):
                for j in range(i + 1, 40):
                    h = (int(states[i]) ^ int(states[j])).bit_count()
                    (same_hamming if labels[i] == labels[j]
                     else different_hamming).append(h)
            records[step] = {
                "components": int(len(sizes)),
                "largest_group": int(max(sizes)),
                "mean_neighbors": float(np.mean((distances < 0.13).sum(axis=1))),
                "interactions_total": int(total_interactions),
                "activity_mean": float(activity.mean()),
                "activity_max": float(activity.max()),
                "activity_std": float(activity.std()),
                "same_component_hamming": float(np.mean(same_hamming)),
                "different_component_hamming": float(np.mean(different_hamming)),
                "within_component_interaction_fraction": (
                    float(same_component / len(encounter_pairs))
                    if len(encounter_pairs) else None),
            }
    return {"seed": seed, "gain": feedback_gain, "snapshots": records}

def run_experiment():
    output = {
        "seeds": list(SEEDS), "steps": 1200, "population": 40,
        "bits_per_cell": 16, "pulse_strength": PULSE,
        "activity_decay": DECAY, "activity_diffusion": DIFFUSION,
        "feedback_gains": list(GAINS), "variants": {},
    }
    for gain in GAINS:
        key = "no_feedback" if gain == 0 else f"feedback_{gain:g}"
        rows = [run_seed(seed, gain) for seed in SEEDS]
        output["variants"][key] = rows
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run_experiment(), indent=2 if args.pretty else None))
