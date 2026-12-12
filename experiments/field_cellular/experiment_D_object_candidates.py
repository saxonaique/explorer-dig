"""D-004: audit persistent, informationally coherent localized configurations."""
from __future__ import annotations
import json
import numpy as np

SEEDS = (3, 7, 21, 42, 99, 2024, 11, 17, 31, 55)
CHECKPOINTS = tuple(range(100, 1201, 100))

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

def contextual_transform(pos, states, i, j, target):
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
    if neighbors:
        source = [int(states[k]) for k in neighbors]
        for bit in range(16):
            ones = sum((value >> bit) & 1 for value in source)
            if 2 * ones > len(source):
                context |= 1 << bit
            elif 2 * ones == len(source) and ((old >> bit) & 1):
                context |= 1 << bit
    else:
        context = old
    a, b = int(states[i]), int(states[j])
    return (a & b) | (a & context) | (b & context)

def simulate(seed, feedback_gain):
    init = np.random.default_rng(seed)
    pos = init.random((40, 2))
    states = init.integers(0, 65536, 40, dtype=np.uint32)
    activity = np.zeros(40, dtype=float)
    move_rng = np.random.default_rng(seed + 2000003)
    interaction_rng = np.random.default_rng(seed + 1000003)
    snapshots = {}

    for step in range(1, 1201):
        delta, distances = geometry(pos)
        near, rep = distances < 0.15, distances < 0.04
        attraction = np.where(near, np.exp(-distances / 0.075), 0.0)
        repulsion = np.where(rep, 5.0 * np.exp(-distances / 0.02), 0.0)
        if feedback_gain:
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
                new = contextual_transform(pos, states, i, j, target)
                changed = (old ^ new).bit_count()
                states[target] = new
                pulses[target] += 0.02 * changed / 16.0

        _, distances = geometry(pos)
        nearby = distances < 0.15
        sums = nearby.astype(float) @ activity
        counts = nearby.sum(axis=1)
        local_mean = np.divide(
            sums, counts, out=activity.copy(), where=counts > 0)
        activity = np.clip(
            0.95 * activity + 0.05 * local_mean + pulses, 0.0, 1.0)

        if step in CHECKPOINTS:
            labels, sizes = components(pos)
            groups = []
            for cid, size in enumerate(sizes):
                if size < 3:
                    continue
                members = set(np.flatnonzero(labels == cid).tolist())
                ids = sorted(members)
                within = [
                    (int(states[a]) ^ int(states[b])).bit_count()
                    for x, a in enumerate(ids) for b in ids[x + 1:]
                ]
                outside = [
                    (int(states[a]) ^ int(states[b])).bit_count()
                    for a in ids for b in range(40) if b not in members
                ]
                groups.append({
                    "members": members, "size": size,
                    "h_in": float(np.mean(within)) if within else 0.0,
                    "h_out": float(np.mean(outside)) if outside else 0.0,
                })
            snapshots[step] = groups
    return snapshots

def track_candidates(snapshots):
    tracks = []
    # Candidate must be coherent, distinct from its exterior, and persist
    # through at least four observations (three 100-step transitions).
    for group in snapshots[300]:
        if group["size"] < 3 or group["h_in"] > 1.0 or group["h_out"] < 3.0:
            continue
        track = [(300, group)]
        current = group
        for step in range(400, 1201, 100):
            candidates = snapshots[step]
            if not candidates:
                break
            best = max(
                candidates,
                key=lambda g: len(current["members"] & g["members"])
                / len(current["members"] | g["members"]))
            jaccard = (
                len(current["members"] & best["members"])
                / len(current["members"] | best["members"]))
            if (jaccard < 0.70 or best["size"] < 3
                    or best["h_in"] > 1.0 or best["h_out"] < 3.0):
                break
            track.append((step, best))
            current = best
        if len(track) >= 4:
            tracks.append(track)
    return tracks

def main():
    output = {"seeds": list(SEEDS), "steps": 1200, "population": 40,
              "bits_per_cell": 16, "group_radius": 0.04,
              "coherence_max_hamming": 1.0,
              "external_separation_min_hamming": 3.0,
              "minimum_consecutive_jaccard": 0.70,
              "minimum_duration_steps": 400, "conditions": {}}
    for gain in (0.0, 1.0):
        rows, all_tracks = [], []
        for seed in SEEDS:
            snaps = simulate(seed, gain)
            tracks = track_candidates(snaps)
            rows.append({"seed": seed, "candidate_tracks": len(tracks)})
            for track in tracks:
                js = [
                    len(track[i][1]["members"] & track[i + 1][1]["members"])
                    / len(track[i][1]["members"] | track[i + 1][1]["members"])
                    for i in range(len(track) - 1)
                ]
                all_tracks.append({
                    "seed": seed, "start_step": track[0][0],
                    "end_step": track[-1][0], "snapshots": len(track),
                    "start_size": track[0][1]["size"],
                    "end_size": track[-1][1]["size"],
                    "mean_step_jaccard": float(np.mean(js)),
                    "mean_internal_hamming": float(np.mean(
                        [x[1]["h_in"] for x in track])),
                    "mean_external_hamming": float(np.mean(
                        [x[1]["h_out"] for x in track])),
                })
        output["conditions"][str(gain)] = {
            "seeds_with_candidate": sum(r["candidate_tracks"] > 0 for r in rows),
            "number_of_tracks": len(all_tracks),
            "mean_track_snapshots": float(np.mean(
                [t["snapshots"] for t in all_tracks])),
            "mean_step_jaccard": float(np.mean(
                [t["mean_step_jaccard"] for t in all_tracks])),
            "mean_internal_hamming": float(np.mean(
                [t["mean_internal_hamming"] for t in all_tracks])),
            "mean_external_hamming": float(np.mean(
                [t["mean_external_hamming"] for t in all_tracks])),
            "per_seed": rows, "tracks": all_tracks,
        }
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()
