"""Experimental dynamic field with constitution by local interaction.

This is an isolated research variant. It does not modify prototype 0.1.
The interaction operator (XOR) is a replaceable test rule, not a DIG axiom.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
import random
from typing import Optional


@dataclass
class ConstitutionConfig:
    initial_cells: int = 24
    bits: int = 12
    interaction_radius: float = 0.22
    interaction_probability: float = 0.35
    max_births_per_step: int = 8
    max_cells: int = 1000
    position_jitter: float = 0.015
    seed: int = 42


@dataclass
class Cell:
    cell_id: int
    information: tuple[int, ...]
    x: float
    y: float
    birth_step: int
    parents: tuple[int, ...] = ()


class ConstitutiveField:
    """Variable-size spatial field; new cells arise from local interactions."""

    def __init__(self, config: Optional[ConstitutionConfig] = None):
        self.config = config or ConstitutionConfig()
        c = self.config
        if c.initial_cells < 2 or c.bits < 1:
            raise ValueError("initial_cells must be >= 2 and bits >= 1")
        if not 0 <= c.interaction_probability <= 1:
            raise ValueError("interaction_probability must be in [0, 1]")
        if c.interaction_radius <= 0 or c.max_births_per_step < 0:
            raise ValueError("radius must be positive and birth cap non-negative")
        if c.max_cells < c.initial_cells:
            raise ValueError("max_cells cannot be below initial_cells")

        self.rng = random.Random(c.seed)
        self.step_count = 0
        self.next_id = 0
        self.cells: dict[int, Cell] = {}
        self.birth_history: list[dict] = []
        self.used_as_parent: set[int] = set()
        self.attempted_interactions = 0
        self.rejected_existing_configuration = 0

        for _ in range(c.initial_cells):
            info = tuple(self.rng.randrange(2) for _ in range(c.bits))
            x, y = self.rng.random(), self.rng.random()
            self._add_cell(info, x, y, 0, ())

    def _add_cell(self, information, x, y, birth_step, parents):
        cell = Cell(self.next_id, tuple(information), x % 1.0, y % 1.0,
                    birth_step, tuple(parents))
        self.cells[cell.cell_id] = cell
        self.next_id += 1
        return cell

    @staticmethod
    def _combine(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
        """Replaceable interaction rule; XOR is only the first test operator."""
        return tuple(x ^ y for x, y in zip(a, b))

    @staticmethod
    def _distance(a: Cell, b: Cell) -> float:
        dx = min(abs(a.x - b.x), 1.0 - abs(a.x - b.x))
        dy = min(abs(a.y - b.y), 1.0 - abs(a.y - b.y))
        return (dx * dx + dy * dy) ** 0.5

    def _midpoint_position(self, a: Cell, b: Cell) -> tuple[float, float]:
        """Midpoint along the shortest path on the periodic domain."""
        dx, dy = b.x - a.x, b.y - a.y
        if dx > 0.5:
            dx -= 1.0
        elif dx < -0.5:
            dx += 1.0
        if dy > 0.5:
            dy -= 1.0
        elif dy < -0.5:
            dy += 1.0
        x = a.x + dx / 2.0 + self.rng.uniform(
            -self.config.position_jitter, self.config.position_jitter
        )
        y = a.y + dy / 2.0 + self.rng.uniform(
            -self.config.position_jitter, self.config.position_jitter
        )
        return x % 1.0, y % 1.0

    def step(self) -> dict:
        c = self.config
        self.step_count += 1
        current = list(self.cells.values())
        candidates = [
            (a.cell_id, b.cell_id)
            for a, b in combinations(current, 2)
            if self._distance(a, b) <= c.interaction_radius
        ]
        self.rng.shuffle(candidates)

        used_this_step: set[int] = set()
        births = 0
        successful_interactions = 0
        for aid, bid in candidates:
            if births >= c.max_births_per_step or len(self.cells) >= c.max_cells:
                break
            if aid in used_this_step or bid in used_this_step:
                continue
            used_this_step.update((aid, bid))
            if self.rng.random() > c.interaction_probability:
                continue

            self.attempted_interactions += 1
            a, b = self.cells[aid], self.cells[bid]
            result = self._combine(a.information, b.information)
            known = {cell.information for cell in self.cells.values()}
            if result in known:
                self.rejected_existing_configuration += 1
                continue

            # The new entity is placed near the interaction, with a small
            # random displacement. The toroidal space has no preferred centre.
            x, y = self._midpoint_position(a, b)
            child = self._add_cell(result, x, y, self.step_count, (aid, bid))
            self.used_as_parent.update((aid, bid))
            self.birth_history.append({
                "cell_id": child.cell_id,
                "step": self.step_count,
                "parents": [aid, bid],
                "information": list(result),
            })
            births += 1
            successful_interactions += 1

        return self.observe(births, successful_interactions, len(candidates))

    def observe(self, births=0, successful_interactions=0, candidate_pairs=0) -> dict:
        unique = {cell.information for cell in self.cells.values()}
        born = [cell for cell in self.cells.values() if cell.birth_step > 0]
        return {
            "step": self.step_count,
            "cell_count": len(self.cells),
            "unique_configurations": len(unique),
            "births_this_step": births,
            "total_births": len(self.birth_history),
            "candidate_pairs": candidate_pairs,
            "successful_interactions": successful_interactions,
            "attempted_interactions_total": self.attempted_interactions,
            "rejected_existing_configuration_total": self.rejected_existing_configuration,
            "born_cells_reused_as_parents": sum(
                1 for cell in born if cell.cell_id in self.used_as_parent
            ),
            "max_birth_depth": self.max_birth_depth(),
        }

    def max_birth_depth(self) -> int:
        depths = {}
        for cell in self.cells.values():
            depths[cell.cell_id] = 0 if not cell.parents else 1 + max(
                depths[parent] for parent in cell.parents
            )
        return max(depths.values(), default=0)

    def run(self, steps: int) -> list[dict]:
        if steps < 0:
            raise ValueError("steps must be non-negative")
        return [self.step() for _ in range(steps)]


if __name__ == "__main__":
    field = ConstitutiveField()
    for row in field.run(100):
        if row["step"] % 10 == 0:
            print(row)
