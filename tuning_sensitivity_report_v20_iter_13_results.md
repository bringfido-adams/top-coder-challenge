# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: -312)**
- **Performance**: Exact Matches: 0, Close Matches: 5, Avg Error: $361.56
- **Parameters**: `{'mileage_rate_long': 0.4393, 'mileage_rate_medium': 0.6732, 'mileage_rate_short': 0.6592, 'overspending_penalty_rate': 0.2677, 'overspending_receipt_pct_multiplier': 0.6396, 'per_diem_long': 105.5315, 'per_diem_medium': 141.8733, 'per_diem_short': 84.3920, 'receipt_min_threshold': 9.0639, 'receipt_pct_long': 0.2916, 'receipt_pct_medium': 0.5730, 'receipt_pct_short': 0.2564, 'spending_limit_long': 95.3938, 'spending_limit_medium': 89.2775, 'spending_limit_short': 52.8614}`

**Configuration 2 (Score: -321)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $350.73
- **Parameters**: `{'mileage_rate_long': 0.7204, 'mileage_rate_medium': 0.9161, 'mileage_rate_short': 0.5782, 'overspending_penalty_rate': 0.2964, 'overspending_receipt_pct_multiplier': 0.6249, 'per_diem_long': 102.0237, 'per_diem_medium': 144.7600, 'per_diem_short': 117.4699, 'receipt_min_threshold': 11.8662, 'receipt_pct_long': 0.3257, 'receipt_pct_medium': 0.5948, 'receipt_pct_short': 0.4857, 'spending_limit_long': 115.5428, 'spending_limit_medium': 116.5770, 'spending_limit_short': 48.9344}`

**Configuration 3 (Score: -357)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $356.98
- **Parameters**: `{'mileage_rate_long': 0.4236, 'mileage_rate_medium': 0.6396, 'mileage_rate_short': 0.8007, 'overspending_penalty_rate': 0.2713, 'overspending_receipt_pct_multiplier': 0.6014, 'per_diem_long': 73.1407, 'per_diem_medium': 152.9880, 'per_diem_short': 86.0195, 'receipt_min_threshold': 9.9803, 'receipt_pct_long': 0.4412, 'receipt_pct_medium': 0.6807, 'receipt_pct_short': 0.4426, 'spending_limit_long': 95.7716, 'spending_limit_medium': 105.5345, 'spending_limit_short': 53.5188}`

**Configuration 4 (Score: -392)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $412.43
- **Parameters**: `{'mileage_rate_long': 0.5355, 'mileage_rate_medium': 0.8933, 'mileage_rate_short': 0.5482, 'overspending_penalty_rate': 0.5013, 'overspending_receipt_pct_multiplier': 0.7266, 'per_diem_long': 88.0232, 'per_diem_medium': 136.1336, 'per_diem_short': 106.4308, 'receipt_min_threshold': 8.6705, 'receipt_pct_long': 0.3287, 'receipt_pct_medium': 0.7345, 'receipt_pct_short': 0.5407, 'spending_limit_long': 101.1216, 'spending_limit_medium': 105.1062, 'spending_limit_short': 62.3467}`

**Configuration 5 (Score: -394)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $433.90
- **Parameters**: `{'mileage_rate_long': 0.3519, 'mileage_rate_medium': 0.7766, 'mileage_rate_short': 0.6479, 'overspending_penalty_rate': 0.3935, 'overspending_receipt_pct_multiplier': 0.6344, 'per_diem_long': 103.7752, 'per_diem_medium': 151.2241, 'per_diem_short': 93.8872, 'receipt_min_threshold': 11.2179, 'receipt_pct_long': 0.4037, 'receipt_pct_medium': 0.4464, 'receipt_pct_short': 0.2389, 'spending_limit_long': 87.1570, 'spending_limit_medium': 93.9269, 'spending_limit_short': 53.4652}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_penalty_rate**: Sensitivity Score = `86.33`
- **mileage_rate_short**: Sensitivity Score = `59.68`
- **receipt_pct_long**: Sensitivity Score = `54.93`
- **per_diem_long**: Sensitivity Score = `51.54`
- **overspending_receipt_pct_multiplier**: Sensitivity Score = `50.87`
- **receipt_min_threshold**: Sensitivity Score = `43.35`
- **receipt_pct_short**: Sensitivity Score = `38.73`
- **receipt_pct_medium**: Sensitivity Score = `35.67`
- **per_diem_medium**: Sensitivity Score = `30.25`
- **spending_limit_medium**: Sensitivity Score = `27.38`
- **mileage_rate_long**: Sensitivity Score = `27.29`
- **spending_limit_short**: Sensitivity Score = `19.73`
- **mileage_rate_medium**: Sensitivity Score = `16.24`
- **spending_limit_long**: Sensitivity Score = `11.28`
- **per_diem_short**: Sensitivity Score = `3.14`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.201` | `+nan` | `-0.004` | `-0.206` |
| **mileage_rate_medium** | `+0.041` | `+nan` | `+0.098` | `-0.029` |
| **mileage_rate_short** | `+0.409` | `+nan` | `+0.003` | `-0.417` |
| **overspending_penalty_rate** | `-0.785` | `+nan` | `-0.029` | `+0.797` |
| **overspending_receipt_pct_multiplier** | `+0.388` | `+nan` | `+0.016` | `-0.394` |
| **per_diem_long** | `+0.095` | `+nan` | `+0.087` | `-0.086` |
| **per_diem_medium** | `+0.163` | `+nan` | `-0.048` | `-0.173` |
| **per_diem_short** | `-0.029` | `+nan` | `-0.244` | `-0.003` |
| **receipt_min_threshold** | `-0.308` | `+nan` | `+0.109` | `+0.329` |
| **receipt_pct_long** | `+0.258` | `+nan` | `+0.026` | `-0.260` |
| **receipt_pct_medium** | `+0.326` | `+nan` | `+0.042` | `-0.327` |
| **receipt_pct_short** | `-0.222` | `+nan` | `-0.113` | `+0.211` |
| **spending_limit_long** | `+0.105` | `+nan` | `+0.303` | `-0.067` |
| **spending_limit_medium** | `-0.234` | `+nan` | `+0.043` | `+0.244` |
| **spending_limit_short** | `-0.178` | `+nan` | `-0.136` | `+0.164` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.201`
- **Top 5 Performing Values**:
  - `value: 0.4393` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 0.7204` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 0.4236` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 0.5355` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 0.3519` (Score: -394, E: 0, C: 4, AE: 433.90)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.041`
- **Top 5 Performing Values**:
  - `value: 0.6732` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 0.9161` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 0.6396` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 0.8933` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 0.7766` (Score: -394, E: 0, C: 4, AE: 433.90)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.409`
- **Top 5 Performing Values**:
  - `value: 0.6592` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 0.5782` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 0.8007` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 0.5482` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 0.6479` (Score: -394, E: 0, C: 4, AE: 433.90)

### overspending_penalty_rate
- **Sensitivity (Correlation with Score)**: `-0.785`
- **Top 5 Performing Values**:
  - `value: 0.2677` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 0.2964` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 0.2713` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 0.5013` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 0.3935` (Score: -394, E: 0, C: 4, AE: 433.90)

### overspending_receipt_pct_multiplier
- **Sensitivity (Correlation with Score)**: `+0.388`
- **Top 5 Performing Values**:
  - `value: 0.6396` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 0.6249` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 0.6014` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 0.7266` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 0.6344` (Score: -394, E: 0, C: 4, AE: 433.90)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.095`
- **Top 5 Performing Values**:
  - `value: 105.5315` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 102.0237` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 73.1407` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 88.0232` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 103.7752` (Score: -394, E: 0, C: 4, AE: 433.90)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.163`
- **Top 5 Performing Values**:
  - `value: 141.8733` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 144.7600` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 152.9880` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 136.1336` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 151.2241` (Score: -394, E: 0, C: 4, AE: 433.90)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.029`
- **Top 5 Performing Values**:
  - `value: 84.3920` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 117.4699` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 86.0195` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 106.4308` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 93.8872` (Score: -394, E: 0, C: 4, AE: 433.90)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.308`
- **Top 5 Performing Values**:
  - `value: 9.0639` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 11.8662` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 9.9803` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 8.6705` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 11.2179` (Score: -394, E: 0, C: 4, AE: 433.90)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `+0.258`
- **Top 5 Performing Values**:
  - `value: 0.2916` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 0.3257` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 0.4412` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 0.3287` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 0.4037` (Score: -394, E: 0, C: 4, AE: 433.90)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.326`
- **Top 5 Performing Values**:
  - `value: 0.5730` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 0.5948` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 0.6807` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 0.7345` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 0.4464` (Score: -394, E: 0, C: 4, AE: 433.90)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.222`
- **Top 5 Performing Values**:
  - `value: 0.2564` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 0.4857` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 0.4426` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 0.5407` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 0.2389` (Score: -394, E: 0, C: 4, AE: 433.90)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.105`
- **Top 5 Performing Values**:
  - `value: 95.3938` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 115.5428` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 95.7716` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 101.1216` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 87.1570` (Score: -394, E: 0, C: 4, AE: 433.90)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.234`
- **Top 5 Performing Values**:
  - `value: 89.2775` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 116.5770` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 105.5345` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 105.1062` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 93.9269` (Score: -394, E: 0, C: 4, AE: 433.90)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.178`
- **Top 5 Performing Values**:
  - `value: 52.8614` (Score: -312, E: 0, C: 5, AE: 361.56)
  - `value: 48.9344` (Score: -321, E: 0, C: 3, AE: 350.73)
  - `value: 53.5188` (Score: -357, E: 0, C: 0, AE: 356.98)
  - `value: 62.3467` (Score: -392, E: 0, C: 2, AE: 412.43)
  - `value: 53.4652` (Score: -394, E: 0, C: 4, AE: 433.90)