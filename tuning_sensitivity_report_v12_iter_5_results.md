# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 683)**
- **Performance**: Exact Matches: 1, Close Matches: 2, Avg Error: $336.84
- **Parameters**: `{'mileage_rate_long': 0.5757, 'mileage_rate_medium': 0.7536, 'mileage_rate_short': 0.8018, 'overspending_per_diem_multiplier': 1.1045, 'per_diem_long': 97.9189, 'per_diem_medium': 133.4240, 'per_diem_short': 122.7628, 'receipt_min_threshold': 10.9041, 'receipt_pct_long': 0.2797, 'receipt_pct_medium': 0.7306, 'receipt_pct_short': 0.4632, 'spending_limit_long': 124.1458, 'spending_limit_medium': 91.6152, 'spending_limit_short': 61.3650}`

**Configuration 2 (Score: -309)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $348.99
- **Parameters**: `{'mileage_rate_long': 0.6702, 'mileage_rate_medium': 0.7516, 'mileage_rate_short': 0.5567, 'overspending_per_diem_multiplier': 1.1347, 'per_diem_long': 105.8981, 'per_diem_medium': 131.8062, 'per_diem_short': 101.6200, 'receipt_min_threshold': 11.8069, 'receipt_pct_long': 0.2872, 'receipt_pct_medium': 0.4919, 'receipt_pct_short': 0.4347, 'spending_limit_long': 91.6996, 'spending_limit_medium': 111.9155, 'spending_limit_short': 67.6186}`

**Configuration 3 (Score: -335)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $364.51
- **Parameters**: `{'mileage_rate_long': 0.6726, 'mileage_rate_medium': 0.8489, 'mileage_rate_short': 0.6483, 'overspending_per_diem_multiplier': 1.0124, 'per_diem_long': 102.0272, 'per_diem_medium': 157.6742, 'per_diem_short': 112.2380, 'receipt_min_threshold': 11.7871, 'receipt_pct_long': 0.2798, 'receipt_pct_medium': 0.4125, 'receipt_pct_short': 0.3848, 'spending_limit_long': 113.9777, 'spending_limit_medium': 102.9051, 'spending_limit_short': 49.3097}`

**Configuration 4 (Score: -335)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $335.09
- **Parameters**: `{'mileage_rate_long': 0.6513, 'mileage_rate_medium': 0.5658, 'mileage_rate_short': 0.6575, 'overspending_per_diem_multiplier': 1.1751, 'per_diem_long': 94.8489, 'per_diem_medium': 134.2633, 'per_diem_short': 117.4126, 'receipt_min_threshold': 10.8565, 'receipt_pct_long': 0.2469, 'receipt_pct_medium': 0.7639, 'receipt_pct_short': 0.5693, 'spending_limit_long': 94.8682, 'spending_limit_medium': 108.8896, 'spending_limit_short': 53.4671}`

**Configuration 5 (Score: -341)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $351.13
- **Parameters**: `{'mileage_rate_long': 0.5782, 'mileage_rate_medium': 0.5285, 'mileage_rate_short': 0.5250, 'overspending_per_diem_multiplier': 1.1930, 'per_diem_long': 94.3641, 'per_diem_medium': 118.5677, 'per_diem_short': 120.4311, 'receipt_min_threshold': 8.7192, 'receipt_pct_long': 0.3088, 'receipt_pct_medium': 0.7964, 'receipt_pct_short': 0.5018, 'spending_limit_long': 96.0478, 'spending_limit_medium': 96.7303, 'spending_limit_short': 55.9090}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `141.88`
- **mileage_rate_long**: Sensitivity Score = `75.15`
- **receipt_min_threshold**: Sensitivity Score = `70.50`
- **mileage_rate_medium**: Sensitivity Score = `69.59`
- **receipt_pct_medium**: Sensitivity Score = `68.79`
- **per_diem_long**: Sensitivity Score = `68.19`
- **receipt_pct_long**: Sensitivity Score = `64.87`
- **mileage_rate_short**: Sensitivity Score = `59.49`
- **per_diem_short**: Sensitivity Score = `48.26`
- **spending_limit_long**: Sensitivity Score = `47.73`
- **spending_limit_medium**: Sensitivity Score = `46.93`
- **receipt_pct_short**: Sensitivity Score = `38.95`
- **per_diem_medium**: Sensitivity Score = `37.14`
- **spending_limit_short**: Sensitivity Score = `34.71`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.115` | `+0.065` | `-0.316` | `-0.169` |
| **mileage_rate_medium** | `+0.063` | `+0.005` | `+0.141` | `-0.094` |
| **mileage_rate_short** | `+0.123` | `+0.123` | `+0.059` | `-0.056` |
| **overspending_per_diem_multiplier** | `+0.631` | `+0.176` | `+0.076` | `-0.947` |
| **per_diem_long** | `+0.215` | `+0.103` | `+0.071` | `-0.256` |
| **per_diem_medium** | `-0.076` | `-0.050` | `-0.029` | `+0.071` |
| **per_diem_short** | `+0.241` | `+0.212` | `-0.113` | `-0.178` |
| **receipt_min_threshold** | `+0.106` | `+0.097` | `+0.040` | `-0.063` |
| **receipt_pct_long** | `-0.095` | `-0.073` | `+0.114` | `+0.094` |
| **receipt_pct_medium** | `+0.039` | `+0.111` | `-0.099` | `+0.068` |
| **receipt_pct_short** | `+0.050` | `+0.047` | `-0.098` | `-0.043` |
| **spending_limit_long** | `+0.183` | `+0.234` | `+0.157` | `-0.003` |
| **spending_limit_medium** | `+0.034` | `-0.100` | `+0.084` | `-0.193` |
| **spending_limit_short** | `-0.020` | `+0.027` | `-0.131` | `+0.059` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.115`
- **Top 5 Performing Values**:
  - `value: 0.5757` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 0.6702` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 0.6726` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 0.6513` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 0.5782` (Score: -341, E: 0, C: 1, AE: 351.13)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.063`
- **Top 5 Performing Values**:
  - `value: 0.7536` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 0.7516` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 0.8489` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 0.5658` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 0.5285` (Score: -341, E: 0, C: 1, AE: 351.13)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.123`
- **Top 5 Performing Values**:
  - `value: 0.8018` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 0.5567` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 0.6483` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 0.6575` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 0.5250` (Score: -341, E: 0, C: 1, AE: 351.13)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.631`
- **Top 5 Performing Values**:
  - `value: 1.1045` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 1.1347` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 1.0124` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 1.1751` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 1.1930` (Score: -341, E: 0, C: 1, AE: 351.13)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.215`
- **Top 5 Performing Values**:
  - `value: 97.9189` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 105.8981` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 102.0272` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 94.8489` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 94.3641` (Score: -341, E: 0, C: 1, AE: 351.13)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.076`
- **Top 5 Performing Values**:
  - `value: 133.4240` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 131.8062` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 157.6742` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 134.2633` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 118.5677` (Score: -341, E: 0, C: 1, AE: 351.13)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.241`
- **Top 5 Performing Values**:
  - `value: 122.7628` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 101.6200` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 112.2380` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 117.4126` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 120.4311` (Score: -341, E: 0, C: 1, AE: 351.13)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.106`
- **Top 5 Performing Values**:
  - `value: 10.9041` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 11.8069` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 11.7871` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 10.8565` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 8.7192` (Score: -341, E: 0, C: 1, AE: 351.13)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.095`
- **Top 5 Performing Values**:
  - `value: 0.2797` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 0.2872` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 0.2798` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 0.2469` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 0.3088` (Score: -341, E: 0, C: 1, AE: 351.13)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.039`
- **Top 5 Performing Values**:
  - `value: 0.7306` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 0.4919` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 0.4125` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 0.7639` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 0.7964` (Score: -341, E: 0, C: 1, AE: 351.13)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.050`
- **Top 5 Performing Values**:
  - `value: 0.4632` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 0.4347` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 0.3848` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 0.5693` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 0.5018` (Score: -341, E: 0, C: 1, AE: 351.13)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.183`
- **Top 5 Performing Values**:
  - `value: 124.1458` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 91.6996` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 113.9777` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 94.8682` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 96.0478` (Score: -341, E: 0, C: 1, AE: 351.13)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.034`
- **Top 5 Performing Values**:
  - `value: 91.6152` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 111.9155` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 102.9051` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 108.8896` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 96.7303` (Score: -341, E: 0, C: 1, AE: 351.13)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.020`
- **Top 5 Performing Values**:
  - `value: 61.3650` (Score: 683, E: 1, C: 2, AE: 336.84)
  - `value: 67.6186` (Score: -309, E: 0, C: 4, AE: 348.99)
  - `value: 49.3097` (Score: -335, E: 0, C: 3, AE: 364.51)
  - `value: 53.4671` (Score: -335, E: 0, C: 0, AE: 335.09)
  - `value: 55.9090` (Score: -341, E: 0, C: 1, AE: 351.13)