# Automated Phase Labeling and Statistical Process Control for Thermochemical Heat Treatment

Demonstrative repository based on a master's thesis project on automated time-series phase labeling using Large Language Models (LLMs), Statistical Process Control (SPC) metrics, and alarm classification for thermochemical heat-treatment telemetry (*carburizing*, *quenching*, and *tempering* stages).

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
