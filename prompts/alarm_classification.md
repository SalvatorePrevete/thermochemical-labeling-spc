# Alarm Taxonomy & SPC Classification Rules

Telemetry anomalies in thermochemical heat-treatment series are categorized into three distinct classes so operators and automated pipelines separate statistical variation from physical/equipment faults:

## 1. Statistical Drift (`statistical_drift`)
- **Definition:** Long-term process shift or instability relative to historical baseline behavior.
- **Metrics:** Sample mean ($\mu$), sample standard deviation ($\sigma$ computed with degrees of freedom $N-1$), and control limits ($\text{LCL}, \text{UCL} = \mu \pm 3\sigma$).
- **Condition:** Observation falls outside control limits ($\text{value} > \text{UCL}$ or $\text{value} < \text{LCL}$) without violating an absolute safety/hardware limit.

## 2. Critical Threshold (`critical_threshold`)
- **Definition:** Immediate violation of absolute historical or hardware/safety operating bounds.
- **Condition:** Observation exceeds `critical_max` or drops below `critical_min` regardless of short-term sample mean/standard deviation.

## 3. Multivariate Incongruence (`multivariate_incongruence`)
- **Definition:** Logical or physical inconsistency across coupled process variables evaluated simultaneously.
- **Example (Demonstrative):** High temperature in the carburizing range (e.g., $\ge 850^\circ\text{C}$) occurring simultaneously with near-zero or missing reactant gas (`%CO` far below expected nominal operating level such as `17.5%`).
