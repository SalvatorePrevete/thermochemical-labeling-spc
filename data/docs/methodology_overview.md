# Methodology Overview

This document summarizes the methodological framework behind the repository for automated time-series phase labeling, Statistical Process Control (SPC), and alarm classification in thermochemical heat-treatment processes.

## 1. Metallurgical & Process Context
Thermochemical heat treatments—such as carburizing followed by quenching and tempering—modify surface properties through thermal and chemical interactions. In carburizing, carbon atoms derived from a controlled reactant atmosphere (such as `%CO`) diffuse interstitially into the austenitic ($\gamma$) crystal lattice of steel within the appropriate temperature window.

## 2. Automated Phase Labeling via Prompting
Rather than relying solely on manual annotation or cold-start-sensitive classical classifiers from scratch, a hybrid/additive prompting strategy combines:
- **Domain Knowledge Injection:** Explicit process and metallurgical rules describing thermal ramps, plateaus, cooling transitions, and atmosphere states (`preheat`, `carburizing`, `quenching`, `tempering`).
- **Gradient & Phase-Transition Triggers:** Attention to both variable levels and step-to-step changes ($\Delta T / \Delta t$) so transitions are captured consistently.

## 3. SPC Metrics & Alarm Taxonomy
- **Statistical Drift:** Evaluated using sample mean ($\mu$), sample standard deviation ($\sigma$ with $N-1$ degrees of freedom), and control limits ($\mu \pm 3\sigma$) to capture gradual shifts or instability.
- **Critical Threshold:** Evaluated against absolute historical or hardware/safety bounds (`critical_min`, `critical_max`) for immediate limit violations.
- **Multivariate Incongruence:** Evaluated by checking coupled physical/chemical variables simultaneously (for example, high temperature in the carburizing range paired with anomalous `%CO` levels).

## 4. Privacy & Synthetic Data Policy
All artifacts, examples, and sample CSV data in this repository are synthetic or demonstrative and exclude real industrial logs, company/plant identifiers, and personal or academic attribution details.
