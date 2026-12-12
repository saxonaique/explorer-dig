"""Track informational ancestry in a fixed-population spatial field.

This is an isolated experiment. It does not modify spatial_field.py.
Population is fixed at 40 cells; there are no births or deaths.
Each interaction XORs two 16-bit states and replaces one randomly selected
participant's state. Provenance is tracked per bit over GF(2).
"""
from __future__ import annotations

import argparse
import json
import numpy as np

SEEDS = (3, 7, 21, 42, 99, 2024, 11, 17, 31, 55)


def run_seed(seed: int, steps: int = 600) -> dict:
    rng = np.random.default_rng(seed)
    n = 40
    positions = rng.random((n, 2))
    states = rng.integers(0, 65536, size=n, dtype=np.uint32)
    # Each bit initially carries a unique source atom: (cell_id, bit_id).
    provenance = [[1 << (cell * 16 + bit) for bit in range(16)]
                  for cell in range(n)]
    interactions_within = 0
    interactions_between = 0
    snapshots = {}

    def minimum_image(delta):
        return delta - np.round(delta)

    def geometry():
        delta = minimum_image(positions[None, :, :] - positions[:, None, :])
        distances = np.sqrt(np.sum(delta * delta, axis=2))
        np.fill_diagonal(distances, np.inf)
        return delta, distances

    def components(radius=0.04):
        _, distances = geometry()
        adjacency = distances < radius
        labels = np.full(n, -1, dtype=int)
        sizes = []
        component_id = 0
        for start in range(n):
            if labels[start] >= 0:
                continue
            stack = [start]
            labels[start] = component_id
            size = 0
            while stack:
                node = stack.pop()
                size += 1
                for other in np.flatnonzero(adjacency[node]):
                    other = int(other)
                    if labels[other] < 0:
                        labels[other] = component_id
                        stack.append(other)
            sizes.append(size)
            component_id += 1
        return labels, sizes

    for step in range(1, steps + 1):
        delta, distances = geometry()
        near = distances < 0.15
        repulsive = distances < 0.04
        weights = (
            np.where(near, np.exp(-distances / (0.15 / 2)), 0.0)
            - np.where(repulsive, 5.0 * np.exp(-distances / (0.04 / 2)), 0.0)
        )
        force = np.sum(delta * weights[:, :, None], axis=1)
        norms = np.linalg.norm(force, axis=1)
        force = force / (1.0 + norms[:, None])
        positions[:] = (
            positions + 0.004 * force
            + rng.normal(0.0, 0.002, positions.shape)
        ) % 1.0

        _, distances = geometry()
        pairs = np.argwhere(np.triu(distances < 0.13, 1))
        if len(pairs):
            attempts = min(2, max(1, n // 20), len(pairs))
            chosen = rng.choice(len(pairs), size=attempts, replace=False)
            labels, _ = components(0.04)
            for pair_index in chosen:
                i, j = map(int, pairs[pair_index])
                if labels[i] == labels[j]:
                    interactions_within += 1
                else:
                    interactions_between += 1
                target = i if rng.random() < 0.5 else j
                states[target] = states[i] ^ states[j]
                provenance[target] = [
                    provenance[i][bit] ^ provenance[j][bit]
                    for bit in range(16)
                ]

        if step in (100, 200, 400, 600):
            labels, sizes = components(0.04)
            recipients = [set() for _ in range(n)]
            for cell in range(n):
                for bit in range(16):
                    mask = provenance[cell][bit]
                    while mask:
                        lowest = mask & -mask
                        source_atom = lowest.bit_length() - 1
                        source_cell = source_atom // 16
                        recipients[source_cell].add(cell)
                        mask ^= lowest

            represented = [source for source, cells in enumerate(recipients)
                           if cells]
            groups_per_source = [
                len({int(labels[cell]) for cell in recipients[source]})
                for source in represented
            ]
            recipients_per_source = [
                len(recipients[source]) for source in represented
            ]
            same_hamming = []
            different_hamming = []
            for a in range(n):
                for b in range(a + 1, n):
                    distance = (int(states[a]) ^ int(states[b])).bit_count()
                    if labels[a] == labels[b]:
                        same_hamming.append(distance)
                    else:
                        different_hamming.append(distance)

            snapshots[str(step)] = {
                "components": len(sizes),
                "largest_component": max(sizes),
                "represented_source_cells": len(represented),
                "mean_recipient_cells_per_source": float(np.mean(recipients_per_source)),
                "mean_components_reached_per_source": float(np.mean(groups_per_source)),
                "mean_hamming_same_component": (
                    float(np.mean(same_hamming)) if same_hamming else None
                ),
                "mean_hamming_different_components": (
                    float(np.mean(different_hamming)) if different_hamming else None
                ),
            }

    return {
        "seed": seed,
        "steps": steps,
        "population": n,
        "interactions_within_components": interactions_within,
        "interactions_between_components": interactions_between,
        "snapshots": snapshots,
    }


def run_experiment(steps: int = 600) -> dict:
    runs = [run_seed(seed, steps) for seed in SEEDS]
    within = sum(run["interactions_within_components"] for run in runs)
    between = sum(run["interactions_between_components"] for run in runs)
    total = within + between
    aggregate = {}
    for step in ("100", "200", "400", "600"):
        keys = (
            "components", "largest_component", "represented_source_cells",
            "mean_recipient_cells_per_source",
            "mean_components_reached_per_source",
            "mean_hamming_same_component",
            "mean_hamming_different_components",
        )
        aggregate[step] = {
            key: float(np.mean([run["snapshots"][step][key] for run in runs]))
            for key in keys
            if all(run["snapshots"][step][key] is not None for run in runs)
        }
    return {
        "seeds": list(SEEDS),
        "steps_per_seed": steps,
        "population_per_seed": 40,
        "total_interactions": total,
        "within_component_interactions": within,
        "between_component_interactions": between,
        "within_component_percent": 100.0 * within / total,
        "between_component_percent": 100.0 * between / total,
        "aggregate_snapshots": aggregate,
        "runs": runs,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=600)
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    result = run_experiment(args.steps)
    print(json.dumps(result, indent=2 if args.pretty else None))
