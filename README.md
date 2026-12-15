# Automated Phase Labeling and Statistical Process Control for Thermochemical Heat Treatment

Repository based on a master's thesis project focusing on automated time-series phase labeling using Large Language Models (LLMs), Statistical Process Control (SPC) metrics, and alarm classification for thermochemical heat-treatment telemetry (carburizing, quenching, and tempering stages).

## Methodology Overview

- **Domain-Informed Data Labeling:** Hybrid/additive prompting strategies incorporating metallurgical and process logic (such as phase transitions, temperature thresholds, and controlled atmosphere conditions) to structure time-series telemetry without relying solely on manual labeling.
- **SPC & Alarm Taxonomy:** Combining descriptive and control metrics ($\mu$, $\sigma$ computed with $N-1$, historical min/max bounds, and control limits) with multi-variable logical checks to separate:
  - **Statistical Drift:** Long-term instability across control limits.
  - **Critical Threshold:** Instantaneous hardware/process limit violations.
  - **Multivariate Incongruence:** Simultaneous mismatch among coupled physical/chemical variables.

## Privacy & Data Disclaimer

All sample datasets, scripts, and reference artifacts in this repository use **synthetic or demonstrative data** with no real industrial logs, proprietary plant identifiers, or personal/academic attribution details.
