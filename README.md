# ADAPT-C: Adaptive Delegation Framework for AI Agents in Online Shopping

## 1. Project Overview

ADAPT-C (Adaptive Delegation for Purchase Tasks with Calibration) is a research framework designed to determine the appropriate level of decision-making delegation to AI agents in online shopping.

The framework considers four main components:

- **S — Agent Nudge Sensitivity:** The agent's sensitivity to environmental nudges.
- **θ — Self-Reported Consumer Trust:** The average self-reported trust level of consumers.
- **R — Perceived Risk:** The average perceived risk associated with delegated purchasing decisions.
- **P — Product Type:** The product classification based on its experiential or material characteristics.

ADAPT-C combines these components to calculate a delegation score and assign one of four delegation levels.

## 2. Repository Structure

```text
ADAPT-C-Project/
├── README.md
└── code/
    ├── main_results.py
    ├── sensitivity_analysis.py
    └── ablation_study.py
```

## 3. Methodology

The ADAPT-C delegation score is calculated using the following formula:

```text
L = w1(1-S) + w2θ + w3(1-R) + w4P
```

The default weights are:

- w1 = 0.30
- w2 = 0.30
- w3 = 0.20
- w4 = 0.20

### Delegation Levels

| Level | Delegation Score | Description |
|---|---|---|
| 1 | L < 0.25 | Recommendation only |
| 2 | 0.25 ≤ L < 0.50 | Recommendation with user approval |
| 3 | 0.50 ≤ L < 0.75 | Decision with human supervision |
| 4 | L ≥ 0.75 | Full autonomy |

## 4. Data and Simulation Setup

The current simulation includes:

- **13 AI models**
- **50 product pairs**
- **650 model-product combinations**

The agent sensitivity scores are normalized using Min-Max normalization.

The consumer-level inputs used in the current simulation are:

- Mean self-reported trust (θ): 0.574
- Mean perceived risk (R): 0.813

The product classification includes:

- 10 experiential product pairs
- 36 material product pairs
- 4 intermediate product pairs

The resulting average product-type value is P = 0.24.

The consumer-level averages are used as fixed inputs in the current simulation rather than as individual-level observations.

## 5. Simulation Assumptions

The simulation uses the following assumed bias rates for each delegation level:

| Delegation Level | Assumed Bias Rate |
|---|---:|
| 1 | 0.10 |
| 2 | 0.25 |
| 3 | 0.45 |
| 4 | 0.60 |

These rates are simulation assumptions, not empirically observed bias rates. They represent an assumed increase in exposure to biased decisions as the level of delegation increases.
The bias rates assigned to the four delegation levels are hypothetical simulation parameters defined for this study. They are not directly estimated from the ABxLab dataset or observed purchasing behavior.

## 6. Main Results

The current simulation produces the following results:

| Metric | Baseline | ADAPT-C |
|---|---:|---:|
| Bias rate | 45.0% | 25.4% |

The estimated reduction is **19.6 percentage points**.

### Delegation Score Distribution

| Delegation Level | Percentage |
|---|---:|
| Level 1 | 22.2% |
| Level 2 | 59.1% |
| Level 3 | 18.8% |
| Level 4 | 0.0% |

- Mean delegation score (L): 0.3884
- Standard deviation: 0.1297
- Total simulated combinations: 650

These results are based on the current simulation configuration and its stated assumptions.

## 7. Sensitivity Analysis

The sensitivity analysis examines five alternative weight configurations to evaluate how changes in the relative importance of the four components affect the framework.

| Scenario | w1 | w2 | w3 | w4 |
|---|---:|---:|---:|---:|
| 1 | 0.25 | 0.25 | 0.25 | 0.25 |
| 2 (Default) | 0.30 | 0.30 | 0.20 | 0.20 |
| 3 | 0.40 | 0.30 | 0.20 | 0.10 |
| 4 | 0.30 | 0.40 | 0.20 | 0.10 |
| 5 | 0.40 | 0.20 | 0.20 | 0.20 |

## 8. Ablation Study

The ablation study evaluates the contribution of each component by removing it from the framework.

| Configuration | Simulated Bias Rate |
|---|---:|
| Full ADAPT-C | 25.4% |
| Without S | 29.0% |
| Without θ | 20.2% |
| Without R | 30.2% |
| Without P | 31.2% |

The results show that removing different components does not necessarily increase the simulated bias rate. Their effects depend on the interactions among the model inputs and the simulation assumptions.

## 9. How to Run

Install the required Python packages:

```bash
pip install numpy pandas matplotlib
```

Run the scripts from the repository's root directory:

```bash
python code/main_results.py
```

```bash
python code/sensitivity_analysis.py
```

```bash
python code/ablation_study.py
```

## 10. Limitations

- Consumer trust (θ) represents self-reported trust, not technically calibrated trust.
- The current simulation uses average consumer-level values for θ and R.
- The bias rates assigned to delegation levels are assumed simulation parameters.
- The simulation results should not be interpreted as direct evidence of real-world purchasing behavior.
- Further empirical validation is required to evaluate the framework in real online shopping environments.

## 11. References

The agent sensitivity data are based on the research of Cherep et al. and the ABxLab project.

The complete bibliographic reference will be added after verification of the final publication details.

---

**Project:** ADAPT-C  
**Research Area:** Artificial Intelligence, E-Commerce, Consumer Trust, and Delegated Decision-Making
