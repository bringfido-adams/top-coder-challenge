# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: -295)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $314.69
- **Parameters**: `{'efficiency_bonus_long': 80.0931, 'efficiency_bonus_medium': 112.5129, 'efficiency_bonus_short': 115.8966, 'efficiency_spending_interaction_factor': 0.1339, 'mileage_rate_long': 0.4725, 'mileage_rate_medium': 0.4809, 'mileage_rate_short': 0.7848, 'overspending_penalty_rate': 0.2555, 'overspending_receipt_pct_multiplier': 0.4982, 'per_diem_long': 86.0418, 'per_diem_medium': 166.3178, 'per_diem_short': 103.3950, 'receipt_min_threshold': 11.9024, 'receipt_pct_long': 0.3935, 'receipt_pct_medium': 0.8789, 'receipt_pct_short': 0.5866, 'spending_limit_long': 124.2750, 'spending_limit_medium': 112.8529, 'spending_limit_short': 48.3326}`

**Configuration 2 (Score: -303)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $322.56
- **Parameters**: `{'efficiency_bonus_long': 113.0779, 'efficiency_bonus_medium': 81.1956, 'efficiency_bonus_short': 112.7685, 'efficiency_spending_interaction_factor': 0.1361, 'mileage_rate_long': 0.4671, 'mileage_rate_medium': 0.4976, 'mileage_rate_short': 0.5766, 'overspending_penalty_rate': 0.2524, 'overspending_receipt_pct_multiplier': 0.7408, 'per_diem_long': 83.0514, 'per_diem_medium': 147.2432, 'per_diem_short': 86.7997, 'receipt_min_threshold': 10.4586, 'receipt_pct_long': 0.3734, 'receipt_pct_medium': 0.8264, 'receipt_pct_short': 0.3967, 'spending_limit_long': 93.8016, 'spending_limit_medium': 94.6087, 'spending_limit_short': 55.0052}`

**Configuration 3 (Score: -354)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $374.38
- **Parameters**: `{'efficiency_bonus_long': 85.1651, 'efficiency_bonus_medium': 119.0363, 'efficiency_bonus_short': 114.6046, 'efficiency_spending_interaction_factor': 0.0915, 'mileage_rate_long': 0.6338, 'mileage_rate_medium': 0.8967, 'mileage_rate_short': 0.5183, 'overspending_penalty_rate': 0.2609, 'overspending_receipt_pct_multiplier': 0.6098, 'per_diem_long': 86.2142, 'per_diem_medium': 147.4633, 'per_diem_short': 115.3397, 'receipt_min_threshold': 11.6069, 'receipt_pct_long': 0.1901, 'receipt_pct_medium': 0.4757, 'receipt_pct_short': 0.4856, 'spending_limit_long': 105.4082, 'spending_limit_medium': 90.9921, 'spending_limit_short': 55.6344}`

**Configuration 4 (Score: -372)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $372.31
- **Parameters**: `{'efficiency_bonus_long': 90.7991, 'efficiency_bonus_medium': 98.5423, 'efficiency_bonus_short': 93.8095, 'efficiency_spending_interaction_factor': 0.0828, 'mileage_rate_long': 0.7475, 'mileage_rate_medium': 0.6761, 'mileage_rate_short': 0.7706, 'overspending_penalty_rate': 0.3778, 'overspending_receipt_pct_multiplier': 0.5994, 'per_diem_long': 103.9120, 'per_diem_medium': 158.8114, 'per_diem_short': 106.6248, 'receipt_min_threshold': 11.8918, 'receipt_pct_long': 0.3360, 'receipt_pct_medium': 0.5630, 'receipt_pct_short': 0.4907, 'spending_limit_long': 120.8741, 'spending_limit_medium': 107.0064, 'spending_limit_short': 60.8858}`

**Configuration 5 (Score: -386)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $395.70
- **Parameters**: `{'efficiency_bonus_long': 101.5998, 'efficiency_bonus_medium': 109.6214, 'efficiency_bonus_short': 100.2697, 'efficiency_spending_interaction_factor': 0.1124, 'mileage_rate_long': 0.6282, 'mileage_rate_medium': 0.6787, 'mileage_rate_short': 0.4517, 'overspending_penalty_rate': 0.4895, 'overspending_receipt_pct_multiplier': 0.6927, 'per_diem_long': 86.7779, 'per_diem_medium': 116.2688, 'per_diem_short': 110.6351, 'receipt_min_threshold': 10.1780, 'receipt_pct_long': 0.3627, 'receipt_pct_medium': 0.6045, 'receipt_pct_short': 0.4717, 'spending_limit_long': 124.5319, 'spending_limit_medium': 86.4363, 'spending_limit_short': 66.5468}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_penalty_rate**: Sensitivity Score = `87.75`
- **efficiency_bonus_short**: Sensitivity Score = `43.33`
- **efficiency_bonus_long**: Sensitivity Score = `42.90`
- **overspending_receipt_pct_multiplier**: Sensitivity Score = `38.46`
- **efficiency_bonus_medium**: Sensitivity Score = `34.47`
- **per_diem_long**: Sensitivity Score = `34.00`
- **receipt_pct_short**: Sensitivity Score = `31.78`
- **spending_limit_long**: Sensitivity Score = `31.24`
- **receipt_pct_long**: Sensitivity Score = `30.37`
- **receipt_min_threshold**: Sensitivity Score = `30.33`
- **receipt_pct_medium**: Sensitivity Score = `29.72`
- **efficiency_spending_interaction_factor**: Sensitivity Score = `23.74`
- **mileage_rate_long**: Sensitivity Score = `22.13`
- **spending_limit_short**: Sensitivity Score = `18.42`
- **per_diem_medium**: Sensitivity Score = `17.83`
- **per_diem_short**: Sensitivity Score = `16.89`
- **mileage_rate_short**: Sensitivity Score = `16.88`
- **mileage_rate_medium**: Sensitivity Score = `14.10`
- **spending_limit_medium**: Sensitivity Score = `11.33`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **efficiency_bonus_long** | `-0.180` | `+nan` | `-0.168` | `+0.160` |
| **efficiency_bonus_medium** | `+0.162` | `+nan` | `+0.023` | `-0.159` |
| **efficiency_bonus_short** | `+0.152` | `+nan` | `+0.096` | `-0.140` |
| **efficiency_spending_interaction_factor** | `-0.011` | `+nan` | `-0.158` | `-0.008` |
| **mileage_rate_long** | `+0.106` | `+nan` | `+0.035` | `-0.102` |
| **mileage_rate_medium** | `+0.110` | `+nan` | `-0.128` | `-0.126` |
| **mileage_rate_short** | `+0.180` | `+nan` | `-0.071` | `-0.189` |
| **overspending_penalty_rate** | `-0.762` | `+nan` | `+0.013` | `+0.764` |
| **overspending_receipt_pct_multiplier** | `+0.400` | `+nan` | `+0.049` | `-0.394` |
| **per_diem_long** | `+0.015` | `+nan` | `-0.001` | `-0.015` |
| **per_diem_medium** | `-0.044` | `+nan` | `-0.095` | `+0.032` |
| **per_diem_short** | `+0.089` | `+nan` | `+0.224` | `-0.062` |
| **receipt_min_threshold** | `+0.256` | `+nan` | `+0.013` | `-0.254` |
| **receipt_pct_long** | `+0.120` | `+nan` | `-0.038` | `-0.124` |
| **receipt_pct_medium** | `+0.057` | `+nan` | `-0.166` | `-0.078` |
| **receipt_pct_short** | `+0.271` | `+nan` | `-0.004` | `-0.271` |
| **spending_limit_long** | `+0.171` | `+nan` | `-0.209` | `-0.197` |
| **spending_limit_medium** | `+0.008` | `+nan` | `+0.156` | `+0.011` |
| **spending_limit_short** | `-0.086` | `+nan` | `-0.291` | `+0.050` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### efficiency_bonus_long
- **Sensitivity (Correlation with Score)**: `-0.180`
- **Top 5 Performing Values**:
  - `value: 80.0931` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 113.0779` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 85.1651` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 90.7991` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 101.5998` (Score: -386, E: 0, C: 1, AE: 395.70)

### efficiency_bonus_medium
- **Sensitivity (Correlation with Score)**: `+0.162`
- **Top 5 Performing Values**:
  - `value: 112.5129` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 81.1956` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 119.0363` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 98.5423` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 109.6214` (Score: -386, E: 0, C: 1, AE: 395.70)

### efficiency_bonus_short
- **Sensitivity (Correlation with Score)**: `+0.152`
- **Top 5 Performing Values**:
  - `value: 115.8966` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 112.7685` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 114.6046` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 93.8095` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 100.2697` (Score: -386, E: 0, C: 1, AE: 395.70)

### efficiency_spending_interaction_factor
- **Sensitivity (Correlation with Score)**: `-0.011`
- **Top 5 Performing Values**:
  - `value: 0.1339` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.1361` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.0915` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.0828` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.1124` (Score: -386, E: 0, C: 1, AE: 395.70)

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.106`
- **Top 5 Performing Values**:
  - `value: 0.4725` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.4671` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.6338` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.7475` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.6282` (Score: -386, E: 0, C: 1, AE: 395.70)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.110`
- **Top 5 Performing Values**:
  - `value: 0.4809` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.4976` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.8967` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.6761` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.6787` (Score: -386, E: 0, C: 1, AE: 395.70)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.180`
- **Top 5 Performing Values**:
  - `value: 0.7848` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.5766` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.5183` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.7706` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.4517` (Score: -386, E: 0, C: 1, AE: 395.70)

### overspending_penalty_rate
- **Sensitivity (Correlation with Score)**: `-0.762`
- **Top 5 Performing Values**:
  - `value: 0.2555` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.2524` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.2609` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.3778` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.4895` (Score: -386, E: 0, C: 1, AE: 395.70)

### overspending_receipt_pct_multiplier
- **Sensitivity (Correlation with Score)**: `+0.400`
- **Top 5 Performing Values**:
  - `value: 0.4982` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.7408` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.6098` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.5994` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.6927` (Score: -386, E: 0, C: 1, AE: 395.70)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.015`
- **Top 5 Performing Values**:
  - `value: 86.0418` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 83.0514` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 86.2142` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 103.9120` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 86.7779` (Score: -386, E: 0, C: 1, AE: 395.70)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.044`
- **Top 5 Performing Values**:
  - `value: 166.3178` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 147.2432` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 147.4633` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 158.8114` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 116.2688` (Score: -386, E: 0, C: 1, AE: 395.70)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.089`
- **Top 5 Performing Values**:
  - `value: 103.3950` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 86.7997` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 115.3397` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 106.6248` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 110.6351` (Score: -386, E: 0, C: 1, AE: 395.70)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.256`
- **Top 5 Performing Values**:
  - `value: 11.9024` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 10.4586` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 11.6069` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 11.8918` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 10.1780` (Score: -386, E: 0, C: 1, AE: 395.70)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `+0.120`
- **Top 5 Performing Values**:
  - `value: 0.3935` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.3734` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.1901` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.3360` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.3627` (Score: -386, E: 0, C: 1, AE: 395.70)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.057`
- **Top 5 Performing Values**:
  - `value: 0.8789` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.8264` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.4757` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.5630` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.6045` (Score: -386, E: 0, C: 1, AE: 395.70)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.271`
- **Top 5 Performing Values**:
  - `value: 0.5866` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 0.3967` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 0.4856` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 0.4907` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 0.4717` (Score: -386, E: 0, C: 1, AE: 395.70)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.171`
- **Top 5 Performing Values**:
  - `value: 124.2750` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 93.8016` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 105.4082` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 120.8741` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 124.5319` (Score: -386, E: 0, C: 1, AE: 395.70)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.008`
- **Top 5 Performing Values**:
  - `value: 112.8529` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 94.6087` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 90.9921` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 107.0064` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 86.4363` (Score: -386, E: 0, C: 1, AE: 395.70)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.086`
- **Top 5 Performing Values**:
  - `value: 48.3326` (Score: -295, E: 0, C: 2, AE: 314.69)
  - `value: 55.0052` (Score: -303, E: 0, C: 2, AE: 322.56)
  - `value: 55.6344` (Score: -354, E: 0, C: 2, AE: 374.38)
  - `value: 60.8858` (Score: -372, E: 0, C: 0, AE: 372.31)
  - `value: 66.5468` (Score: -386, E: 0, C: 1, AE: 395.70)