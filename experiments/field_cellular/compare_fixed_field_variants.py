"""Compare four fixed-population informational-field variants.

Experimental prototype; isolated from spatial_field.py.
40 cells, 16-bit states, 2D toroidal space, 600-step default.
No births or deaths. Ten fixed seeds.
"""
import argparse
import json
import numpy as np

SEEDS = (3, 7, 21, 42, 99, 2024, 11, 17, 31, 55)
VARIANTS = ("base", "move", "partial", "combined")\nBITCOUNT = np.unpackbits(\n    np.arange(65536, dtype=np.uint16).view(np.uint8).reshape(-1, 2), axis=1\n).sum(axis=1).astype(np.uint8)


def sim(seed, variant="combined", steps=600):
    n = 40
    rng = np.random.default_rng(seed)
    pos = rng.random((n, 2))
    states = rng.integers(0, 65536, size=n, dtype=np.uint32)
    info_rng = np.random.default_rng(seed + 1000003) if variant in ("partial", "combined") else rng
    move_rng = np.random.default_rng(seed + 2000003) if variant in ("partial", "combined") else rng
    prov = [[1 << (c * 16 + b) for b in range(16)] for c in range(n)]
    within = between = 0

    def geom():
        delta = pos[None, :, :] - pos[:, None, :]
        delta -= np.round(delta)
        d = np.sqrt((delta ** 2).sum(2))
        np.fill_diagonal(d, np.inf)
        return delta, d

    def components():
        _, d = geom()
        adjacency = d < 0.04
        labels = np.full(n, -1)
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
                    if labels[other] < 0:
                        labels[other] = component_id
                        stack.append(int(other))
            sizes.append(size)
            component_id += 1
        return labels, sizes

    for _ in range(steps):
        delta, distances = geom()
        near = distances < 0.15
        repulsive = distances < 0.04
        weights = (
            np.where(near, np.exp(-distances / 0.075), 0.0)
            - np.where(repulsive, 5.0 * np.exp(-distances / 0.02), 0.0)
        )
        force = np.sum(delta * weights[:, :, None], axis=1)
        if variant in ("move", "combined"):
            similarity = 1.0 - BITCOUNT[(states[:, None] ^ states[None, :]).astype(np.uint16)] / 16.0
            force += 0.125 * np.sum(
                delta * np.where(near, similarity, 0.0)[:, :, None], axis=1
            )
        force /= 1 + np.linalg.norm(force, axis=1)[:, None]
        pos[:] = (
            pos + 0.004 * force + move_rng.normal(0, 0.002, pos.shape)
        ) % 1.0

        _, distances = geom()
        pairs = np.argwhere(np.triu(distances < 0.13, 1))
        if len(pairs):
            chosen = info_rng.choice(len(pairs), size=min(2, len(pairs)), replace=False)
            labels, _ = components()
            for pair_index in chosen:
                i, j = map(int, pairs[pair_index])
                if labels[i] == labels[j]:
                    within += 1
                else:
                    between += 1
                target = i if info_rng.random() < 0.5 else j
                if variant in ("partial", "combined"):
                    hamming = int(states[i] ^ states[j]).bit_count()
                    fraction = 0.15 + 0.35 * (hamming / 16)
                    count = max(1, int(round(fraction * 16)))
                    bits = info_rng.choice(16, size=count, replace=False)
                    new_state = int(states[target])
                    new_prov = list(prov[target])
                    xor_state = int(states[i]) ^ int(states[j])
                    for bit_value in bits:
                        bit = int(bit_value)
                        if (xor_state >> bit) & 1:
                            new_state |= 1 << bit
                        else:
                            new_state &= ~(1 << bit)
                        new_prov[bit] = prov[i][bit] ^ prov[j][bit]
                    states[target] = new_state
                    prov[target] = new_prov
                else:
                    states[target] = int(states[i]) ^ int(states[j])
                    prov[target] = [
                        prov[i][bit] ^ prov[j][bit] for bit in range(16)
                    ]

    labels, sizes = components()
    recipients = [set() for _ in range(n)]
    for cell in range(n):
        for bit in range(16):
            mask = prov[cell][bit]
            while mask:
                lowest = mask & -mask
                source_cell = (lowest.bit_length() - 1) // 16
                recipients[source_cell].add(cell)
                mask ^= lowest
    represented = [source for source in range(n) if recipients[source]]
    same_hamming = []
    different_hamming = []
    for a in range(n):
        for b in range(a + 1, n):
            distance = (int(states[a]) ^ int(states[b])).bit_count()
            (same_hamming if labels[a] == labels[b] else different_hamming).append(distance)

    return {
        "components": len(sizes),
        "largest": max(sizes),
        "within": within,
        "between": between,
        "recipients": float(np.mean([len(recipients[s]) for s in represented])),
        "groups": float(np.mean([
            len({int(labels[cell]) for cell in recipients[s]}) for s in represented
        ])),
        "represented": len(represented),
        "hsame": float(np.mean(same_hamming)),
        "hdiff": float(np.mean(different_hamming)),
    }


def run_experiment(steps=600):
    per_seed = {
        variant: [sim(seed, variant, steps) for seed in SEEDS]
        for variant in VARIANTS
    }
    keys = (
        "components", "largest", "within", "between", "recipients",
        "groups", "represented", "hsame", "hdiff",
    )
    means = {
        variant: {
            key: float(np.mean([result[key] for result in per_seed[variant]]))
            for key in keys
        }
        for variant in VARIANTS
    }
    return {
        "seeds": list(SEEDS),
        "steps": steps,
        "population": 40,
        "means": means,
        "per_seed": per_seed,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=600)
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    print(json.dumps(
        run_experiment(args.steps),
        indent=2 if args.pretty else None,
    ))
