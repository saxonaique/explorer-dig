"""DIG informational cell field — experimental prototype 0.1.

This is a new experimental model. It does not modify DIG Explorer v1.0.
Each lattice cell owns a state, a memory and a local entropy-like activity
variable. Cells interact through a configurable neighbourhood.

The variable called entropy here is a provisional DIG modelling variable;
it is NOT Shannon, von Neumann or thermodynamic entropy.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Literal, Optional, List
import json
import numpy as np


Boundary = Literal["wrap", "reflect"]


@dataclass
class FieldConfig:
    rows: int = 32
    cols: int = 32
    coupling: float = 0.18       # communication strength
    memory_rate: float = 0.035   # how quickly memory follows cell state
    memory_pull: float = 0.025   # influence of own memory on state
    entropy_rate: float = 0.04   # adaptation rate of local entropy variable
    entropy_base: float = 0.08   # initial local entropy level
    perturbation: float = 0.06   # amplitude of entropy-modulated perturbations
    state_relaxation: float = 0.01
    boundary: Boundary = "wrap"
    seed: int = 42


class InformationalField:
    """A 2-D field of autonomous, communicating informational cells."""

    def __init__(self, config: Optional[FieldConfig] = None):
        self.config = config or FieldConfig()
        c = self.config
        if c.rows < 2 or c.cols < 2:
            raise ValueError("The field must be at least 2 x 2.")
        if c.boundary not in ("wrap", "reflect"):
            raise ValueError("boundary must be 'wrap' or 'reflect'.")
        self.rng = np.random.default_rng(c.seed)
        shape = (c.rows, c.cols)
        # Each cell starts with its own state, memory and entropy variable.
        self.state = self.rng.normal(0.0, 0.025, shape)
        self.memory = self.state.copy()
        self.entropy = np.full(shape, c.entropy_base, dtype=float)
        self.step_count = 0
        self.last_activity = np.zeros(shape, dtype=float)

    def _neighbour_mean(self, values: np.ndarray) -> np.ndarray:
        if self.config.boundary == "wrap":
            shifted = [np.roll(values, (dr, dc), axis=(0, 1))
                       for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                       if (dr, dc) != (0, 0)]
            return sum(shifted) / 8.0
        padded = np.pad(values, 1, mode="reflect")
        neighbours = [padded[1 + dr:1 + dr + values.shape[0],
                              1 + dc:1 + dc + values.shape[1]]
                      for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                      if (dr, dc) != (0, 0)]
        return sum(neighbours) / 8.0

    def step(self) -> dict:
        c = self.config
        old = self.state
        neighbour_mean = self._neighbour_mean(old)
        communication = neighbour_mean - old

        # A cell is influenced by its own memory and by neighbouring cells.
        noise = self.rng.normal(0.0, 1.0, old.shape)
        drive = (c.coupling * communication
                 + c.memory_pull * (self.memory - old)
                 - c.state_relaxation * old
                 + c.perturbation * np.sqrt(np.maximum(self.entropy, 0.0)) * noise)
        new_state = np.clip(old + drive, -1.0, 1.0)

        activity = np.abs(new_state - old)
        # Local entropy-like variable tracks activity and relaxes toward it.
        new_entropy = np.clip(
            self.entropy + c.entropy_rate * (activity - self.entropy),
            0.0, 1.0
        )
        # Each cell updates its own memory; no shared/global memory is imposed.
        new_memory = np.clip(
            self.memory + c.memory_rate * (new_state - self.memory),
            -1.0, 1.0
        )

        self.state = new_state
        self.memory = new_memory
        self.entropy = new_entropy
        self.last_activity = activity
        self.step_count += 1
        return self.observe()

    def observe(self) -> dict:
        """Global and local diagnostics; no structures are pre-labelled."""
        s = self.state
        n = self._neighbour_mean(s)
        corr_num = float(np.mean((s - s.mean()) * (n - n.mean())))
        corr_den = float(s.std() * n.std())
        return {
            "step": self.step_count,
            "mean_state": float(s.mean()),
            "state_std": float(s.std()),
            "mean_memory": float(self.memory.mean()),
            "mean_entropy": float(self.entropy.mean()),
            "entropy_std": float(self.entropy.std()),
            "mean_activity": float(self.last_activity.mean()),
            "max_activity": float(self.last_activity.max()),
            "neighbour_correlation": corr_num / corr_den if corr_den > 1e-12 else 0.0,
        }

    def run(self, steps: int, window: int = 100) -> List[dict]:
        """Run continuously and return one observation per exploration window."""
        if steps < 0 or window < 1:
            raise ValueError("steps must be >= 0 and window must be >= 1.")
        windows = []
        for _ in range(steps):
            metrics = self.step()
            if self.step_count % window == 0:
                windows.append(metrics)
        if steps and self.step_count % window:
            windows.append(self.observe())
        return windows

    def snapshot(self) -> dict:
        """Capture a complete field state for later comparison or resumption."""
        return {
            "config": asdict(self.config),
            "step": self.step_count,
            "state": self.state.tolist(),
            "memory": self.memory.tolist(),
            "entropy": self.entropy.tolist(),
            "last_activity": self.last_activity.tolist(),
            "rng_state": self.rng.bit_generator.state,
        }

    def save_snapshot(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.snapshot(), f, ensure_ascii=False)

    @classmethod
    def load_snapshot(cls, path: str) -> "InformationalField":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        field = cls(FieldConfig(**data["config"]))
        field.state = np.asarray(data["state"], dtype=float)
        field.memory = np.asarray(data["memory"], dtype=float)
        field.entropy = np.asarray(data["entropy"], dtype=float)
        field.last_activity = np.asarray(data["last_activity"], dtype=float)
        field.step_count = int(data["step"])
        field.rng.bit_generator.state = data["rng_state"]
        return field


if __name__ == "__main__":
    field = InformationalField()
    print("DIG informational field — prototype 0.1")
    print("Config:", asdict(field.config))
    for window in field.run(steps=2000, window=100):
        print(json.dumps(window, ensure_ascii=False))
