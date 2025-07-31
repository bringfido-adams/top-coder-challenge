# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: -315)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $354.50
- **Parameters**: `{'mileage_rate_long': 0.5894, 'mileage_rate_medium': 0.5606, 'mileage_rate_short': 0.7790, 'overspending_per_diem_multiplier': 1.1531, 'per_diem_long': 87.4872, 'per_diem_medium': 137.5987, 'per_diem_short': 119.8737, 'receipt_min_threshold': 11.1130, 'receipt_pct_long': 0.4655, 'receipt_pct_medium': 0.3860, 'receipt_pct_short': 0.4469, 'spending_limit_long': 100.8614, 'spending_limit_medium': 81.4540, 'spending_limit_short': 68.5800}`

**Configuration 2 (Score: -320)**
- **Performance**: Exact Matches: 0, Close Matches: 5, Avg Error: $370.47
- **Parameters**: `{'mileage_rate_long': 0.7309, 'mileage_rate_medium': 0.9282, 'mileage_rate_short': 0.5194, 'overspending_per_diem_multiplier': 1.1537, 'per_diem_long': 105.4171, 'per_diem_medium': 165.5049, 'per_diem_short': 91.2381, 'receipt_min_threshold': 9.0907, 'receipt_pct_long': 0.2518, 'receipt_pct_medium': 0.8523, 'receipt_pct_short': 0.2489, 'spending_limit_long': 94.6098, 'spending_limit_medium': 116.8109, 'spending_limit_short': 60.2524}`

**Configuration 3 (Score: -327)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $337.41
- **Parameters**: `{'mileage_rate_long': 0.6703, 'mileage_rate_medium': 0.7828, 'mileage_rate_short': 0.8378, 'overspending_per_diem_multiplier': 1.1802, 'per_diem_long': 96.0307, 'per_diem_medium': 126.8389, 'per_diem_short': 85.9215, 'receipt_min_threshold': 10.5625, 'receipt_pct_long': 0.4027, 'receipt_pct_medium': 0.8042, 'receipt_pct_short': 0.2350, 'spending_limit_long': 84.0739, 'spending_limit_medium': 100.0908, 'spending_limit_short': 65.3066}`

**Configuration 4 (Score: -348)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $347.83
- **Parameters**: `{'mileage_rate_long': 0.3378, 'mileage_rate_medium': 0.5495, 'mileage_rate_short': 0.7944, 'overspending_per_diem_multiplier': 1.1880, 'per_diem_long': 101.9576, 'per_diem_medium': 136.5015, 'per_diem_short': 118.2997, 'receipt_min_threshold': 11.3481, 'receipt_pct_long': 0.4578, 'receipt_pct_medium': 0.4445, 'receipt_pct_short': 0.3143, 'spending_limit_long': 92.9888, 'spending_limit_medium': 109.7220, 'spending_limit_short': 67.5403}`

**Configuration 5 (Score: -352)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $372.41
- **Parameters**: `{'mileage_rate_long': 0.4145, 'mileage_rate_medium': 0.5428, 'mileage_rate_short': 0.4981, 'overspending_per_diem_multiplier': 1.1641, 'per_diem_long': 102.6841, 'per_diem_medium': 133.9539, 'per_diem_short': 118.7710, 'receipt_min_threshold': 8.9930, 'receipt_pct_long': 0.5137, 'receipt_pct_medium': 0.5223, 'receipt_pct_short': 0.3008, 'spending_limit_long': 113.3549, 'spending_limit_medium': 89.5143, 'spending_limit_short': 52.3381}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `113.62`
- **mileage_rate_medium**: Sensitivity Score = `53.28`
- **per_diem_short**: Sensitivity Score = `47.97`
- **mileage_rate_long**: Sensitivity Score = `47.32`
- **spending_limit_long**: Sensitivity Score = `46.89`
- **mileage_rate_short**: Sensitivity Score = `33.32`
- **spending_limit_medium**: Sensitivity Score = `30.16`
- **spending_limit_short**: Sensitivity Score = `27.73`
- **receipt_pct_medium**: Sensitivity Score = `26.74`
- **receipt_min_threshold**: Sensitivity Score = `22.81`
- **per_diem_medium**: Sensitivity Score = `20.99`
- **per_diem_long**: Sensitivity Score = `18.49`
- **receipt_pct_short**: Sensitivity Score = `15.09`
- **receipt_pct_long**: Sensitivity Score = `10.20`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.423` | `+nan` | `+0.011` | `-0.421` |
| **mileage_rate_medium** | `-0.031` | `+nan` | `+0.041` | `+0.036` |
| **mileage_rate_short** | `+0.122` | `+nan` | `-0.158` | `-0.141` |
| **overspending_per_diem_multiplier** | `+0.953` | `+nan` | `-0.000` | `-0.952` |
| **per_diem_long** | `+0.057` | `+nan` | `-0.130` | `-0.072` |
| **per_diem_medium** | `+0.101` | `+nan` | `+0.108` | `-0.089` |
| **per_diem_short** | `+0.100` | `+nan` | `-0.081` | `-0.109` |
| **receipt_min_threshold** | `+0.093` | `+nan` | `-0.211` | `-0.117` |
| **receipt_pct_long** | `-0.077` | `+nan` | `-0.078` | `+0.068` |
| **receipt_pct_medium** | `-0.112` | `+nan` | `+0.114` | `+0.125` |
| **receipt_pct_short** | `-0.031` | `+nan` | `+0.097` | `+0.042` |
| **spending_limit_long** | `+0.241` | `+nan` | `-0.004` | `-0.241` |
| **spending_limit_medium** | `+0.082` | `+nan` | `+0.234` | `-0.055` |
| **spending_limit_short** | `+0.004` | `+nan` | `-0.038` | `-0.008` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.423`
- **Top 5 Performing Values**:
  - `value: 0.5894` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 0.7309` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 0.6703` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 0.3378` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 0.4145` (Score: -352, E: 0, C: 2, AE: 372.41)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `-0.031`
- **Top 5 Performing Values**:
  - `value: 0.5606` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 0.9282` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 0.7828` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 0.5495` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 0.5428` (Score: -352, E: 0, C: 2, AE: 372.41)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.122`
- **Top 5 Performing Values**:
  - `value: 0.7790` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 0.5194` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 0.8378` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 0.7944` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 0.4981` (Score: -352, E: 0, C: 2, AE: 372.41)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.953`
- **Top 5 Performing Values**:
  - `value: 1.1531` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 1.1537` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 1.1802` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 1.1880` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 1.1641` (Score: -352, E: 0, C: 2, AE: 372.41)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.057`
- **Top 5 Performing Values**:
  - `value: 87.4872` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 105.4171` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 96.0307` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 101.9576` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 102.6841` (Score: -352, E: 0, C: 2, AE: 372.41)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.101`
- **Top 5 Performing Values**:
  - `value: 137.5987` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 165.5049` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 126.8389` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 136.5015` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 133.9539` (Score: -352, E: 0, C: 2, AE: 372.41)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.100`
- **Top 5 Performing Values**:
  - `value: 119.8737` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 91.2381` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 85.9215` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 118.2997` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 118.7710` (Score: -352, E: 0, C: 2, AE: 372.41)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.093`
- **Top 5 Performing Values**:
  - `value: 11.1130` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 9.0907` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 10.5625` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 11.3481` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 8.9930` (Score: -352, E: 0, C: 2, AE: 372.41)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.077`
- **Top 5 Performing Values**:
  - `value: 0.4655` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 0.2518` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 0.4027` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 0.4578` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 0.5137` (Score: -352, E: 0, C: 2, AE: 372.41)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.112`
- **Top 5 Performing Values**:
  - `value: 0.3860` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 0.8523` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 0.8042` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 0.4445` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 0.5223` (Score: -352, E: 0, C: 2, AE: 372.41)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.031`
- **Top 5 Performing Values**:
  - `value: 0.4469` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 0.2489` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 0.2350` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 0.3143` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 0.3008` (Score: -352, E: 0, C: 2, AE: 372.41)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.241`
- **Top 5 Performing Values**:
  - `value: 100.8614` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 94.6098` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 84.0739` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 92.9888` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 113.3549` (Score: -352, E: 0, C: 2, AE: 372.41)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.082`
- **Top 5 Performing Values**:
  - `value: 81.4540` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 116.8109` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 100.0908` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 109.7220` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 89.5143` (Score: -352, E: 0, C: 2, AE: 372.41)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.004`
- **Top 5 Performing Values**:
  - `value: 68.5800` (Score: -315, E: 0, C: 4, AE: 354.50)
  - `value: 60.2524` (Score: -320, E: 0, C: 5, AE: 370.47)
  - `value: 65.3066` (Score: -327, E: 0, C: 1, AE: 337.41)
  - `value: 67.5403` (Score: -348, E: 0, C: 0, AE: 347.83)
  - `value: 52.3381` (Score: -352, E: 0, C: 2, AE: 372.41)