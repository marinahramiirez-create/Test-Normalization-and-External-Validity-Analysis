# Test-Normalization-and-External-Validity-Analysis (AAE3)

![Validity](https://img.shields.io/badge/Analysis-External%20Validity-red)
![Standardization](https://img.shields.io/badge/Process-Norming%20%26%20Typification-blue)
![Scale](https://img.shields.io/badge/Instrument-CD--RISC%2010-orange)

## Project Overview
This repository contains the final phase of the psychometric evaluation of the **Connor-Davidson Resilience Scale (CD-RISC 10)**. This stage focuses on providing evidence of validity in relation to other variables (Satisfaction with Life and Affect) and establishing normative data (percentiles and Z scores) for clinical and research interpretation.

## Methodology & Analysis
The study follows a correlational and normative design:
1. **Evidence of Validity:** Correlation analysis between Resilience (CD-RISC 10) and:
   - **SWLS:** Satisfaction with Life Scale (Convergent validity).
   - **PANAS:** Positive and Negative Affect Schedule (Discriminant/Convergent validity).
2. **Standardization (Norming):** Transformation of raw scores into standardized metrics:
   - **Z-Scores:** To determine the position of an individual relative to the mean.
   - **Percentiles:** To provide a rank based interpretation of scores.

## Dataset Description
| File | Features | Description |
| :--- | :--- | :--- |
| `DATOS ESTUDIO 1 AAE3.csv` | 4 Variables | Total scores for CD-RISC 10, SWLS, Positive Affect, and Negative Affect. |

---

## Key Results

### 1. External Validity (Correlations)
The CD-RISC 10 demonstrated strong evidence of validity through its relationship with external constructs:
* **Resilience & Life Satisfaction (SWLS):** Positive correlation ($r = .553, p < .01$), supporting convergent validity.
* **Resilience & Affect (PANAS):** - Positive correlation with **Positive Affect** ($r = .531$).
  - Negative correlation with **Negative Affect** ($r = -.394$).

### 2. Normative Data & Typification
Based on the sample mean ($\bar{x} = 25.3$) and standard deviation ($SD = 7.37$), scoring norms were established:
* **Z-Score Calculation:** Formula applied: $Z = (X - 25.3) / 7.37$.
* **Interpretation Example:** A raw score of **26** corresponds to the **54th percentile**, indicating average-high resilience levels.

## Final Conclusions
1. **Theoretical Consistency:** The CD-RISC 10 behaves as expected theoretically, showing that higher resilience is associated with greater life satisfaction and positive emotions.
2. **Practical Utility:** The established norms allow for the conversion of raw scores into meaningful psychological profiles.
3. **Comprehensive Validation:** This study completes the psychometric battery, confirming that the instrument is not only reliable (AAE2) and well-structured (AAE1) but also valid against external criteria.

---

## Technical Stack
* **Analysis:** Correlation Matrices (Pearson), Z-Score Transformation, Percentile Mapping.
* **Software:** R / SPSS.
