"""Statistical Process Control (SPC) metrics for time-series telemetry."""

from __future__ import annotations

import math
from typing import Iterable


def compute_spc_summary(values: Iterable[float], sigma_multiplier: float = 3.0) -> dict[str, float]:
    """Compute sample mean, sample std (N-1), min/max, and control limits.

    Args:
        values: Iterable of numerical telemetry observations.
        sigma_multiplier: Multiplier for control limits around the mean (default 3.0).

    Returns:
        Dictionary with count, mean, std_ddof1, min_val, max_val, lcl, and ucl.
    """
    data = [float(v) for v in values]
    n = len(data)
    if n < 2:
        raise ValueError("At least two observations are required to compute sample std (N-1).")

    mean_val = sum(data) / n
    variance_ddof1 = sum((x - mean_val) ** 2 for x in data) / (n - 1)
    std_ddof1 = math.sqrt(variance_ddof1)

    min_val = min(data)
    max_val = max(data)
    lcl = mean_val - sigma_multiplier * std_ddof1
    ucl = mean_val + sigma_multiplier * std_ddof1

    return {
        "count": float(n),
        "mean": mean_val,
        "std_ddof1": std_ddof1,
        "min_val": min_val,
        "max_val": max_val,
        "lcl": lcl,
        "ucl": ucl,
    }


def classify_observation(
    value: float,
    stats: dict[str, float],
    critical_min: float | None = None,
    critical_max: float | None = None,
) -> str:
    """Classify a single observation against critical bounds and statistical control limits."""
    if critical_max is not None and value > critical_max:
        return "critical_threshold_high"
    if critical_min is not None and value < critical_min:
        return "critical_threshold_low"
    if value > stats["ucl"] or value < stats["lcl"]:
        return "statistical_drift"
    return "in_control"
