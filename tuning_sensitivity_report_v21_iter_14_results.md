# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 437)**
- **Performance**: Exact Matches: 1, Close Matches: 3, Avg Error: $592.86
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.1484, 'mileage_rate_long': 0.6633, 'mileage_rate_medium': 0.4881, 'mileage_rate_short': 0.6949, 'overspending_penalty_rate': 0.5906, 'overspending_receipt_pct_multiplier': 0.3587, 'per_diem_long': 82.0275, 'per_diem_medium': 137.3164, 'per_diem_short': 93.9736, 'receipt_min_threshold': 11.5972, 'receipt_pct_long': 0.4616, 'receipt_pct_medium': 0.6953, 'receipt_pct_short': 0.3333, 'spending_limit_long': 110.3963, 'spending_limit_medium': 106.4256, 'spending_limit_short': 48.1874}`

**Configuration 2 (Score: -320)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $339.94
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.1487, 'mileage_rate_long': 0.3607, 'mileage_rate_medium': 0.6220, 'mileage_rate_short': 0.8846, 'overspending_penalty_rate': 0.2940, 'overspending_receipt_pct_multiplier': 0.6947, 'per_diem_long': 73.0296, 'per_diem_medium': 154.4398, 'per_diem_short': 113.0999, 'receipt_min_threshold': 11.7219, 'receipt_pct_long': 0.4421, 'receipt_pct_medium': 0.6552, 'receipt_pct_short': 0.2925, 'spending_limit_long': 113.5989, 'spending_limit_medium': 87.1794, 'spending_limit_short': 59.5210}`

**Configuration 3 (Score: -323)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $363.10
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.1373, 'mileage_rate_long': 0.4612, 'mileage_rate_medium': 0.8119, 'mileage_rate_short': 0.5623, 'overspending_penalty_rate': 0.2783, 'overspending_receipt_pct_multiplier': 0.7096, 'per_diem_long': 83.8877, 'per_diem_medium': 149.0989, 'per_diem_short': 93.1723, 'receipt_min_threshold': 10.3302, 'receipt_pct_long': 0.4013, 'receipt_pct_medium': 0.7809, 'receipt_pct_short': 0.2416, 'spending_limit_long': 117.3863, 'spending_limit_medium': 94.8711, 'spending_limit_short': 48.1700}`

**Configuration 4 (Score: -325)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $345.24
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.0662, 'mileage_rate_long': 0.5520, 'mileage_rate_medium': 0.3963, 'mileage_rate_short': 0.7095, 'overspending_penalty_rate': 0.2729, 'overspending_receipt_pct_multiplier': 0.5423, 'per_diem_long': 100.3908, 'per_diem_medium': 148.6163, 'per_diem_short': 104.8634, 'receipt_min_threshold': 9.8508, 'receipt_pct_long': 0.4603, 'receipt_pct_medium': 0.7414, 'receipt_pct_short': 0.2824, 'spending_limit_long': 101.6435, 'spending_limit_medium': 93.6015, 'spending_limit_short': 66.1343}`

**Configuration 5 (Score: -354)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $354.11
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.1342, 'mileage_rate_long': 0.6280, 'mileage_rate_medium': 0.4733, 'mileage_rate_short': 0.5633, 'overspending_penalty_rate': 0.2859, 'overspending_receipt_pct_multiplier': 0.7171, 'per_diem_long': 85.6690, 'per_diem_medium': 158.4038, 'per_diem_short': 96.1065, 'receipt_min_threshold': 10.5629, 'receipt_pct_long': 0.1831, 'receipt_pct_medium': 0.5583, 'receipt_pct_short': 0.4487, 'spending_limit_long': 107.7692, 'spending_limit_medium': 85.3361, 'spending_limit_short': 64.4373}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_penalty_rate**: Sensitivity Score = `75.74`
- **receipt_pct_long**: Sensitivity Score = `73.66`
- **mileage_rate_long**: Sensitivity Score = `70.48`
- **spending_limit_long**: Sensitivity Score = `61.69`
- **receipt_pct_medium**: Sensitivity Score = `49.90`
- **efficiency_spending_interaction_factor**: Sensitivity Score = `44.28`
- **per_diem_short**: Sensitivity Score = `39.94`
- **mileage_rate_short**: Sensitivity Score = `39.37`
- **overspending_receipt_pct_multiplier**: Sensitivity Score = `37.39`
- **mileage_rate_medium**: Sensitivity Score = `36.31`
- **spending_limit_short**: Sensitivity Score = `32.66`
- **per_diem_long**: Sensitivity Score = `32.57`
- **spending_limit_medium**: Sensitivity Score = `31.62`
- **per_diem_medium**: Sensitivity Score = `27.23`
- **receipt_pct_short**: Sensitivity Score = `27.09`
- **receipt_min_threshold**: Sensitivity Score = `22.64`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **efficiency_spending_interaction_factor** | `+0.110` | `+0.202` | `-0.077` | `+0.089` |
| **mileage_rate_long** | `+0.266` | `+0.129` | `+0.233` | `-0.235` |
| **mileage_rate_medium** | `-0.118` | `-0.178` | `+0.231` | `-0.024` |
| **mileage_rate_short** | `+0.031` | `+0.058` | `-0.065` | `+0.021` |
| **overspending_penalty_rate** | `-0.353` | `+0.092` | `+0.095` | `+0.736` |
| **overspending_receipt_pct_multiplier** | `+0.154` | `-0.115` | `+0.222` | `-0.393` |
| **per_diem_long** | `-0.084` | `-0.125` | `-0.143` | `-0.054` |
| **per_diem_medium** | `+0.059` | `-0.056` | `+0.050` | `-0.172` |
| **per_diem_short** | `-0.227` | `-0.117` | `-0.329` | `+0.174` |
| **receipt_min_threshold** | `+0.095` | `+0.196` | `-0.202` | `+0.090` |
| **receipt_pct_long** | `+0.323` | `+0.166` | `+0.126` | `-0.291` |
| **receipt_pct_medium** | `+0.070` | `+0.038` | `+0.194` | `-0.039` |
| **receipt_pct_short** | `+0.012` | `-0.064` | `+0.204` | `-0.083` |
| **spending_limit_long** | `+0.254` | `+0.048` | `+0.387` | `-0.308` |
| **spending_limit_medium** | `+0.051` | `+0.067` | `+0.072` | `+0.018` |
| **spending_limit_short** | `-0.183` | `-0.263` | `-0.010` | `-0.064` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### efficiency_spending_interaction_factor
- **Sensitivity (Correlation with Score)**: `+0.110`
- **Top 5 Performing Values**:
  - `value: 0.1484` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.1487` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.1373` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.0662` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.1342` (Score: -354, E: 0, C: 0, AE: 354.11)

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.266`
- **Top 5 Performing Values**:
  - `value: 0.6633` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.3607` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.4612` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.5520` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.6280` (Score: -354, E: 0, C: 0, AE: 354.11)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `-0.118`
- **Top 5 Performing Values**:
  - `value: 0.4881` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.6220` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.8119` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.3963` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.4733` (Score: -354, E: 0, C: 0, AE: 354.11)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.031`
- **Top 5 Performing Values**:
  - `value: 0.6949` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.8846` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.5623` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.7095` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.5633` (Score: -354, E: 0, C: 0, AE: 354.11)

### overspending_penalty_rate
- **Sensitivity (Correlation with Score)**: `-0.353`
- **Top 5 Performing Values**:
  - `value: 0.5906` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.2940` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.2783` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.2729` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.2859` (Score: -354, E: 0, C: 0, AE: 354.11)

### overspending_receipt_pct_multiplier
- **Sensitivity (Correlation with Score)**: `+0.154`
- **Top 5 Performing Values**:
  - `value: 0.3587` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.6947` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.7096` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.5423` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.7171` (Score: -354, E: 0, C: 0, AE: 354.11)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.084`
- **Top 5 Performing Values**:
  - `value: 82.0275` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 73.0296` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 83.8877` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 100.3908` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 85.6690` (Score: -354, E: 0, C: 0, AE: 354.11)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.059`
- **Top 5 Performing Values**:
  - `value: 137.3164` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 154.4398` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 149.0989` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 148.6163` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 158.4038` (Score: -354, E: 0, C: 0, AE: 354.11)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.227`
- **Top 5 Performing Values**:
  - `value: 93.9736` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 113.0999` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 93.1723` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 104.8634` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 96.1065` (Score: -354, E: 0, C: 0, AE: 354.11)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.095`
- **Top 5 Performing Values**:
  - `value: 11.5972` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 11.7219` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 10.3302` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 9.8508` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 10.5629` (Score: -354, E: 0, C: 0, AE: 354.11)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `+0.323`
- **Top 5 Performing Values**:
  - `value: 0.4616` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.4421` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.4013` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.4603` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.1831` (Score: -354, E: 0, C: 0, AE: 354.11)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.070`
- **Top 5 Performing Values**:
  - `value: 0.6953` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.6552` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.7809` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.7414` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.5583` (Score: -354, E: 0, C: 0, AE: 354.11)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.012`
- **Top 5 Performing Values**:
  - `value: 0.3333` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 0.2925` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 0.2416` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 0.2824` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 0.4487` (Score: -354, E: 0, C: 0, AE: 354.11)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.254`
- **Top 5 Performing Values**:
  - `value: 110.3963` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 113.5989` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 117.3863` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 101.6435` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 107.7692` (Score: -354, E: 0, C: 0, AE: 354.11)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.051`
- **Top 5 Performing Values**:
  - `value: 106.4256` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 87.1794` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 94.8711` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 93.6015` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 85.3361` (Score: -354, E: 0, C: 0, AE: 354.11)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.183`
- **Top 5 Performing Values**:
  - `value: 48.1874` (Score: 437, E: 1, C: 3, AE: 592.86)
  - `value: 59.5210` (Score: -320, E: 0, C: 2, AE: 339.94)
  - `value: 48.1700` (Score: -323, E: 0, C: 4, AE: 363.10)
  - `value: 66.1343` (Score: -325, E: 0, C: 2, AE: 345.24)
  - `value: 64.4373` (Score: -354, E: 0, C: 0, AE: 354.11)