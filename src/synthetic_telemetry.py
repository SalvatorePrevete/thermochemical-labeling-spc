"""Synthetic telemetry generator for thermochemical heat-treatment phases."""

from __future__ import annotations

import csv
import math
import random
from pathlib import Path


def generate_synthetic_cycle(
    seed: int = 42,
    inject_multivariate_anomaly: bool = True,
) -> list[dict[str, str | int | float]]:
    """Generate a synthetic time-series cycle covering preheat, carburizing, quench, and temper."""
    rng = random.Random(seed)
    rows: list[dict[str, str | int | float]] = []

    # 1. Preheat phase: rising temperature, controlled gas at 0.0
    for step in range(1, 16):
        temp = 120.0 + step * 48.0 + rng.gauss(0.0, 4.0)
        co_pct = 0.0
        rows.append(
            {
                "step": step,
                "phase": "preheat",
                "temp_c": round(temp, 2),
                "co_pct": round(co_pct, 2),
                "alarm_flag": "none",
            }
        )

    # 2. Carburizing phase: austenitic high-temp plateau with controlled %CO around 17.5%
    for step in range(16, 46):
        temp = 910.0 + rng.gauss(0.0, 5.0)
        co_pct = 17.5 + rng.gauss(0.0, 0.25)
        alarm = "none"

        # Optional synthetic multivariate incongruence: high temp without %CO atmosphere
        if inject_multivariate_anomaly and step in (32, 33):
            co_pct = round(max(0.0, rng.gauss(0.4, 0.2)), 2)
            alarm = "multivariate_incongruence"

        # Optional synthetic statistical drift near end of phase
        if step == 44:
            temp = round(910.0 + 3.6 * 5.0, 2)
            alarm = "statistical_drift"

        rows.append(
            {
                "step": step,
                "phase": "carburizing",
                "temp_c": round(temp, 2),
                "co_pct": round(co_pct, 2),
                "alarm_flag": alarm,
            }
        )

    # 3. Quenching phase: rapid drop in temperature, gas off
    for step in range(46, 54):
        decay = math.exp(-(step - 45) * 0.65)
        temp = 80.0 + 820.0 * decay + rng.gauss(0.0, 8.0)
        co_pct = 0.0
        rows.append(
            {
                "step": step,
                "phase": "quenching",
                "temp_c": round(temp, 2),
                "co_pct": round(co_pct, 2),
                "alarm_flag": "none",
            }
        )

    # 4. Tempering phase: low-temperature stress relief plateau
    for step in range(54, 66):
        temp = 180.0 + rng.gauss(0.0, 3.0)
        co_pct = 0.0
        rows.append(
            {
                "step": step,
                "phase": "tempering",
                "temp_c": round(temp, 2),
                "co_pct": round(co_pct, 2),
                "alarm_flag": "none",
            }
        )

    return rows


def write_synthetic_csv(output_path: str | Path, seed: int = 42) -> Path:
    """Write synthetic telemetry rows to a CSV file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = generate_synthetic_cycle(seed=seed)

    fieldnames = ["step", "phase", "temp_c", "co_pct", "alarm_flag"]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return path


if __name__ == "__main__":
    out = write_synthetic_csv("data/sample_synthetic.csv")
    print(f"Generated synthetic dataset at: {out}")
