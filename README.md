# Automated Phase Labeling and Statistical Process Control for Thermochemical Heat Treatment

Demonstrative repository based on a tiennal's thesis project on automated time-series phase labeling using Large Language Models (LLMs), Statistical Process Control (SPC) metrics, and alarm classification for thermochemical heat-treatment telemetry (*carburizing*, *quenching*, and *tempering* stages).

## Key Components

- **Domain-Informed Phase Labeling:** Hybrid/additive prompting combining metallurgical and thermal-process rules (e.g., austenitic $\gamma$ stability range, interstitial carbon diffusion via controlled `%CO` atmosphere, thermal ramps/plateaus, and cooling transitions) to segment time-series data.
- **SPC & Alarm Taxonomy:** Descriptive and control statistics—sample mean ($\mu$), sample standard deviation ($\sigma$ with $N-1$ degrees of freedom), historical min/max, and control limits ($\mu \pm 3\sigma$)—paired with multi-variable checks to distinguish:
  - **Statistical Drift (`statistical_drift`):** Process shift or instability across control limits.
  - **Critical Threshold (`critical_threshold`):** Violation of absolute safety or hardware/process bounds.
  - **Multivariate Incongruence (`multivariate_incongruence`):** Simultaneous mismatch between coupled physical/chemical variables (for instance, high temperature in the carburizing range with anomalous `%CO` levels).
 
## Repository Structure

```text
thermochemical-labeling-spc/
├── .gitignore
├── README.md
├── docs/
│   └── methodology_overview.md
├── prompts/
│   ├── hybrid_labeling_prompt.md
│   └── alarm_classification.md
├── src/
│   ├── spc_metrics.py
│   └── synthetic_telemetry.py
└── data/
    └── sample_synthetic.csv
```

## Quick Start (Synthetic Demo)

```bash
python src/synthetic_telemetry.py
```
You can also inspect data/sample_synthetic.csv directly or import compute_spc_summary and classify_observation from src/spc_metrics.py.

## Scope, Limitations & Privacy Notice
- **Demonstrative Scope:** This repository provides a methodological and prototypal reference; it is not intended as a production safety or furnace-control system.

- **Synthetic Data Only:** All datasets, examples, and scripts rely exclusively on synthetic or demonstrative artifacts. No real industrial logs, company or plant identifiers, credentials, or personal/academic attribution details are included.
