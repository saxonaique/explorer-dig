"""Spatial informational-cell field — experimental prototype 0.1.

Independent branch experiment. Does not modify field.py or the original Explorer.
Positions live on a periodic 2-D unit square. Spatial rules are provisional.
"""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np


@dataclass
class SpatialConfig:
    initial_cells: int = 40
    max_cells: int = 128
    steps: int = 600
    attraction: float = 0.004
    repulsion: float = 5.0
    movement_noise: float = 0.002
    attraction_radius: float = 0.15
    repulsion_radius: float = 0.04
    interaction_radius: float = 0.13
    seed: int = 42


class SpatialInformationalField:
    """Mobile cells with local attraction/repulsion and XOR constitution."""

    def __init__(self, config: SpatialConfig | None = None):
        self.config = config or SpatialConfig()
        c = self.config
        if c.initial_cells < 2 or c.max_cells < c.initial_cells:
            raise ValueError("Require 2 <= initial_cells <= max_cells.")
        if min(c.attraction_radius, c.repulsion_radius, c.interaction_radius) <= 0:
            raise ValueError("All radii must be positive.")
        self.rng = np.random.default_rng(c.seed)
        self.positions = self.rng.random((c.initial_cells, 2))
        self.states = self.rng.integers(0, 65536, size=c.initial_cells, dtype=np.uint32)
        self.energy = np.full(c.initial_cells, 8.0)
        self.seen = set(map(int, self.states))
        self.births = 0
        self.deaths = 0
        self.interactions = 0
        self.step_count = 0

    @staticmethod
    def _minimum_image(delta):
        return delta - np.round(delta)

    def _distances(self):
        delta = self._minimum_image(self.positions[None, :, :] - self.positions[:, None, :])
        distances = np.sqrt(np.sum(delta * delta, axis=2))
        np.fill_diagonal(distances, np.inf)
        return delta, distances

    def _move(self):
        c = self.config
        delta, distances = self._distances()
        near = distances < c.attraction_radius
        rep = distances < c.repulsion_radius
        weights = (np.where(near, np.exp(-distances / (c.attraction_radius / 2)), 0.0)
                   - np.where(rep, c.repulsion * np.exp(-distances / (c.repulsion_radius / 2)), 0.0))
        force = np.sum(delta * weights[:, :, None], axis=1)
        norms = np.linalg.norm(force, axis=1)
        force = force / (1.0 + norms[:, None])
        self.positions = (self.positions + c.attraction * force
                          + self.rng.normal(0.0, c.movement_noise, self.positions.shape)) % 1.0

    def _interact(self):
        c = self.config
        delta, distances = self._distances()
        pairs = np.argwhere(np.triu(distances < c.interaction_radius, 1))
        if not len(pairs):
            return
        attempts = min(4, max(1, len(self.states) // 20), len(pairs))
        chosen = self.rng.choice(len(pairs), size=attempts, replace=False)
        for k in chosen:
            i, j = pairs[k]
            self.interactions += 1
            child = int(self.states[i] ^ self.states[j])
            if child not in self.seen and len(self.states) < c.max_cells:
                self.seen.add(child)
                self.births += 1
                dv = self._minimum_image(self.positions[j] - self.positions[i])
                child_position = (self.positions[i] + 0.5 * dv
                                  + self.rng.normal(0.0, 0.008, 2)) % 1.0
                self.positions = np.vstack((self.positions, child_position))
                self.states = np.append(self.states, np.uint32(child))
                self.energy = np.append(self.energy, 8.0)
                self.energy[i] = min(15.0, self.energy[i] + 0.3)
                self.energy[j] = min(15.0, self.energy[j] + 0.3)
            else:
                self.energy[i] -= 0.002
                self.energy[j] -= 0.002

    def step(self):
        self._move()
        self.energy -= 0.001
        self._interact()
        alive = self.energy > 0
        self.deaths += int(np.sum(~alive))
        self.positions = self.positions[alive]
        self.states = self.states[alive]
        self.energy = self.energy[alive]
        self.step_count += 1
        return self.observe()

    def cluster_sizes(self, radius: float = 0.04):
        """Connected-component sizes using a chosen spatial-neighbour radius."""
        if radius <= 0:
            raise ValueError("radius must be positive.")
        n = len(self.positions)
        if n == 0:
            return []
        _, distances = self._distances()
        adjacency = distances < radius
        visited = set()
        sizes = []
        for start in range(n):
            if start in visited:
                continue
            stack = [start]
            visited.add(start)
            size = 0
            while stack:
                node = stack.pop()
                size += 1
                for other in np.flatnonzero(adjacency[node]):
                    other = int(other)
                    if other not in visited:
                        visited.add(other)
                        stack.append(other)
            sizes.append(size)
        return sorted(sizes, reverse=True)

    def observe(self):
        n = len(self.positions)
        _, distances = self._distances() if n > 1 else (None, np.empty((n, n)))
        neighbour_counts = np.sum(distances < self.config.interaction_radius, axis=1) if n > 1 else np.zeros(n)
        return {
            "step": self.step_count,
            "cells": n,
            "unique_configurations": len(self.seen),
            "births": self.births,
            "deaths": self.deaths,
            "interactions": self.interactions,
            "mean_neighbours": float(np.mean(neighbour_counts)) if n else 0.0,
            "cluster_sizes": self.cluster_sizes(),
        }

    def run(self, steps: int | None = None, window: int = 100):
        count = self.config.steps if steps is None else steps
        if count < 0 or window < 1:
            raise ValueError("steps must be non-negative and window positive.")
        records = []
        for _ in range(count):
            metrics = self.step()
            if self.step_count % window == 0:
                records.append(metrics)
        if count and self.step_count % window:
            records.append(self.observe())
        return records


if __name__ == "__main__":
    field = SpatialInformationalField()
    for row in field.run():
        print(row)
