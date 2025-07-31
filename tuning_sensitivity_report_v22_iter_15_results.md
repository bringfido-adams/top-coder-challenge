# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 594)**
- **Performance**: Exact Matches: 1, Close Matches: 5, Avg Error: $456.04
- **Parameters**: `{'mileage_rate_long': 0.4312, 'mileage_rate_medium': 0.8378, 'mileage_rate_short': 0.3221, 'overspending_penalty_rate': 0.3296, 'overspending_receipt_pct_multiplier': 0.7089, 'per_diem_long': 81.1335, 'per_diem_medium': 155.3853, 'per_diem_short': 106.1711, 'receipt_min_threshold': 9.0781, 'receipt_pct_long': 0.1837, 'receipt_pct_medium': 0.7556, 'receipt_pct_short': 0.5990, 'spending_limit_long': 100.8005, 'spending_limit_medium': 83.2017, 'spending_limit_short': 52.0371}`

**Configuration 2 (Score: 390)**
- **Performance**: Exact Matches: 1, Close Matches: 2, Avg Error: $630.16
- **Parameters**: `{'mileage_rate_long': 0.6080, 'mileage_rate_medium': 0.5156, 'mileage_rate_short': 0.9384, 'overspending_penalty_rate': 0.6022, 'overspending_receipt_pct_multiplier': 0.4706, 'per_diem_long': 76.4609, 'per_diem_medium': 160.0492, 'per_diem_short': 121.5015, 'receipt_min_threshold': 9.2013, 'receipt_pct_long': 0.3294, 'receipt_pct_medium': 0.3647, 'receipt_pct_short': 0.3352, 'spending_limit_long': 90.6090, 'spending_limit_medium': 106.2661, 'spending_limit_short': 62.1176}`

**Configuration 3 (Score: -262)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $271.58
- **Parameters**: `{'mileage_rate_long': 0.5646, 'mileage_rate_medium': 0.4287, 'mileage_rate_short': 0.9376, 'overspending_penalty_rate': 0.2557, 'overspending_receipt_pct_multiplier': 0.7052, 'per_diem_long': 78.5580, 'per_diem_medium': 147.8297, 'per_diem_short': 87.6052, 'receipt_min_threshold': 8.5723, 'receipt_pct_long': 0.5044, 'receipt_pct_medium': 0.3824, 'receipt_pct_short': 0.4514, 'spending_limit_long': 119.1440, 'spending_limit_medium': 109.2598, 'spending_limit_short': 54.4325}`

**Configuration 4 (Score: -292)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $321.96
- **Parameters**: `{'mileage_rate_long': 0.6129, 'mileage_rate_medium': 0.4040, 'mileage_rate_short': 0.8287, 'overspending_penalty_rate': 0.4035, 'overspending_receipt_pct_multiplier': 0.7208, 'per_diem_long': 104.3481, 'per_diem_medium': 134.3564, 'per_diem_short': 117.5495, 'receipt_min_threshold': 9.8493, 'receipt_pct_long': 0.2028, 'receipt_pct_medium': 0.8594, 'receipt_pct_short': 0.5183, 'spending_limit_long': 124.1934, 'spending_limit_medium': 106.8879, 'spending_limit_short': 49.1744}`

**Configuration 5 (Score: -320)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $349.99
- **Parameters**: `{'mileage_rate_long': 0.4239, 'mileage_rate_medium': 0.6287, 'mileage_rate_short': 0.5378, 'overspending_penalty_rate': 0.4123, 'overspending_receipt_pct_multiplier': 0.7313, 'per_diem_long': 90.5631, 'per_diem_medium': 162.9388, 'per_diem_short': 120.9832, 'receipt_min_threshold': 8.1985, 'receipt_pct_long': 0.4884, 'receipt_pct_medium': 0.5581, 'receipt_pct_short': 0.3566, 'spending_limit_long': 110.8730, 'spending_limit_medium': 106.7438, 'spending_limit_short': 57.1930}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_receipt_pct_multiplier**: Sensitivity Score = `104.46`
- **overspending_penalty_rate**: Sensitivity Score = `96.54`
- **spending_limit_medium**: Sensitivity Score = `86.12`
- **per_diem_long**: Sensitivity Score = `71.60`
- **receipt_min_threshold**: Sensitivity Score = `68.69`
- **per_diem_short**: Sensitivity Score = `62.36`
- **receipt_pct_short**: Sensitivity Score = `60.86`
- **mileage_rate_medium**: Sensitivity Score = `59.72`
- **receipt_pct_long**: Sensitivity Score = `53.51`
- **mileage_rate_long**: Sensitivity Score = `49.87`
- **mileage_rate_short**: Sensitivity Score = `44.99`
- **spending_limit_short**: Sensitivity Score = `44.73`
- **per_diem_medium**: Sensitivity Score = `44.59`
- **receipt_pct_medium**: Sensitivity Score = `35.82`
- **spending_limit_long**: Sensitivity Score = `28.87`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.060` | `+0.009` | `-0.143` | `-0.142` |
| **mileage_rate_medium** | `-0.017` | `-0.003` | `+0.057` | `+0.040` |
| **mileage_rate_short** | `+0.022` | `+0.015` | `-0.117` | `-0.039` |
| **overspending_penalty_rate** | `-0.362` | `-0.050` | `-0.083` | `+0.709` |
| **overspending_receipt_pct_multiplier** | `+0.368` | `+0.131` | `+0.057` | `-0.562` |
| **per_diem_long** | `-0.221` | `-0.261` | `-0.029` | `-0.029` |
| **per_diem_medium** | `+0.200` | `+0.187` | `-0.052` | `-0.085` |
| **per_diem_short** | `+0.226` | `+0.183` | `+0.093` | `-0.131` |
| **receipt_min_threshold** | `-0.154` | `-0.142` | `+0.074` | `+0.075` |
| **receipt_pct_long** | `-0.081` | `-0.157` | `-0.092` | `-0.146` |
| **receipt_pct_medium** | `-0.022` | `-0.049` | `+0.212` | `-0.017` |
| **receipt_pct_short** | `+0.186` | `+0.115` | `+0.165` | `-0.165` |
| **spending_limit_long** | `+0.052` | `-0.143` | `-0.150` | `-0.428` |
| **spending_limit_medium** | `-0.040` | `-0.123` | `+0.164` | `-0.133` |
| **spending_limit_short** | `-0.056` | `+0.009` | `-0.016` | `+0.143` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.060`
- **Top 5 Performing Values**:
  - `value: 0.4312` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 0.6080` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 0.5646` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 0.6129` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 0.4239` (Score: -320, E: 0, C: 3, AE: 349.99)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `-0.017`
- **Top 5 Performing Values**:
  - `value: 0.8378` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 0.5156` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 0.4287` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 0.4040` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 0.6287` (Score: -320, E: 0, C: 3, AE: 349.99)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.022`
- **Top 5 Performing Values**:
  - `value: 0.3221` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 0.9384` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 0.9376` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 0.8287` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 0.5378` (Score: -320, E: 0, C: 3, AE: 349.99)

### overspending_penalty_rate
- **Sensitivity (Correlation with Score)**: `-0.362`
- **Top 5 Performing Values**:
  - `value: 0.3296` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 0.6022` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 0.2557` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 0.4035` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 0.4123` (Score: -320, E: 0, C: 3, AE: 349.99)

### overspending_receipt_pct_multiplier
- **Sensitivity (Correlation with Score)**: `+0.368`
- **Top 5 Performing Values**:
  - `value: 0.7089` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 0.4706` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 0.7052` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 0.7208` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 0.7313` (Score: -320, E: 0, C: 3, AE: 349.99)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.221`
- **Top 5 Performing Values**:
  - `value: 81.1335` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 76.4609` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 78.5580` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 104.3481` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 90.5631` (Score: -320, E: 0, C: 3, AE: 349.99)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.200`
- **Top 5 Performing Values**:
  - `value: 155.3853` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 160.0492` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 147.8297` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 134.3564` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 162.9388` (Score: -320, E: 0, C: 3, AE: 349.99)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.226`
- **Top 5 Performing Values**:
  - `value: 106.1711` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 121.5015` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 87.6052` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 117.5495` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 120.9832` (Score: -320, E: 0, C: 3, AE: 349.99)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.154`
- **Top 5 Performing Values**:
  - `value: 9.0781` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 9.2013` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 8.5723` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 9.8493` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 8.1985` (Score: -320, E: 0, C: 3, AE: 349.99)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.081`
- **Top 5 Performing Values**:
  - `value: 0.1837` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 0.3294` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 0.5044` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 0.2028` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 0.4884` (Score: -320, E: 0, C: 3, AE: 349.99)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.022`
- **Top 5 Performing Values**:
  - `value: 0.7556` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 0.3647` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 0.3824` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 0.8594` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 0.5581` (Score: -320, E: 0, C: 3, AE: 349.99)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.186`
- **Top 5 Performing Values**:
  - `value: 0.5990` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 0.3352` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 0.4514` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 0.5183` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 0.3566` (Score: -320, E: 0, C: 3, AE: 349.99)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.052`
- **Top 5 Performing Values**:
  - `value: 100.8005` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 90.6090` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 119.1440` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 124.1934` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 110.8730` (Score: -320, E: 0, C: 3, AE: 349.99)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.040`
- **Top 5 Performing Values**:
  - `value: 83.2017` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 106.2661` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 109.2598` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 106.8879` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 106.7438` (Score: -320, E: 0, C: 3, AE: 349.99)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.056`
- **Top 5 Performing Values**:
  - `value: 52.0371` (Score: 594, E: 1, C: 5, AE: 456.04)
  - `value: 62.1176` (Score: 390, E: 1, C: 2, AE: 630.16)
  - `value: 54.4325` (Score: -262, E: 0, C: 1, AE: 271.58)
  - `value: 49.1744` (Score: -292, E: 0, C: 3, AE: 321.96)
  - `value: 57.1930` (Score: -320, E: 0, C: 3, AE: 349.99)