# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 1579)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $501.19
- **Parameters**: `{'per_diem_long': 90.0195, 'receipt_min_threshold': 10.0000, 'spending_limit_long': 105.0000, 'spending_limit_medium': 100.0000, 'spending_limit_short': 60.0000}`

**Configuration 2 (Score: 1579)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $501.19
- **Parameters**: `{'per_diem_short': 102.5125}`

**Configuration 3 (Score: 1579)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $501.19
- **Parameters**: `{'per_diem_medium': 140.0000}`

**Configuration 4 (Score: 1579)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $501.19
- **Parameters**: `{'per_diem_short': 102.5125}`

**Configuration 5 (Score: 1579)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $501.19
- **Parameters**: `{'per_diem_medium': 140.0000}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **mileage_rate_short**: Sensitivity Score = `519.08`
- **receipt_pct_short**: Sensitivity Score = `518.25`
- **per_diem_short**: Sensitivity Score = `470.70`
- **per_diem_long**: Sensitivity Score = `447.02`
- **mileage_rate_long**: Sensitivity Score = `291.78`
- **receipt_pct_long**: Sensitivity Score = `271.65`
- **overspending_per_diem_multiplier**: Sensitivity Score = `9.37`
- **mileage_rate_medium**: Sensitivity Score = `4.66`
- **per_diem_medium**: Sensitivity Score = `3.61`
- **receipt_min_threshold**: Sensitivity Score = `2.00`
- **spending_limit_long**: Sensitivity Score = `0.69`
- **receipt_pct_medium**: Sensitivity Score = `0.42`
- **spending_limit_medium**: Sensitivity Score = `0.11`
- **spending_limit_short**: Sensitivity Score = `0.01`

### Correlation Matrix

*Not enough data to compute correlations.*

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.010`
- **Top 5 Performing Values**:
  - `value: 0.5001` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.5001` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.5001` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.5001` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.5001` (Score: 1579, E: 2, C: 8, AE: 501.19)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.052`
- **Top 5 Performing Values**:
  - `value: 0.6550` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6550` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6550` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6550` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6550` (Score: 1579, E: 2, C: 8, AE: 501.19)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 0.6292` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6292` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6292` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6292` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6292` (Score: 1579, E: 2, C: 8, AE: 501.19)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.728`
- **Top 5 Performing Values**:
  - `value: 0.7814` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.7814` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.7814` (Score: 1579, E: 2, C: 8, AE: 501.20)
  - `value: 0.7814` (Score: 1579, E: 2, C: 8, AE: 501.20)
  - `value: 0.7814` (Score: 1579, E: 2, C: 8, AE: 501.20)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 90.0195` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 90.0195` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 90.0195` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 90.0195` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 90.0195` (Score: 1579, E: 2, C: 8, AE: 501.19)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.811`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 140.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 140.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 140.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 140.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.006`
- **Top 5 Performing Values**:
  - `value: 102.5125` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 102.5125` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 102.5125` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 102.5125` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 102.5125` (Score: 1579, E: 2, C: 8, AE: 501.19)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.603`
- **Top 5 Performing Values**:
  - `value: 10.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 10.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 10.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 10.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 9.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.069`
- **Top 5 Performing Values**:
  - `value: 0.3243` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.3243` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.3243` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.3243` (Score: 1579, E: 2, C: 8, AE: 501.31)
  - `value: 0.3243` (Score: 1579, E: 2, C: 8, AE: 501.31)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.999`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.6000` (Score: 1579, E: 2, C: 8, AE: 501.19)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.447`
- **Top 5 Performing Values**:
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 501.19)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.962`
- **Top 5 Performing Values**:
  - `value: 105.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 105.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 104.6875` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 104.8438` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 104.9219` (Score: 1579, E: 2, C: 8, AE: 501.19)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.970`
- **Top 5 Performing Values**:
  - `value: 100.0391` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 100.0195` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 100.0098` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 100.0049` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 100.0024` (Score: 1579, E: 2, C: 8, AE: 501.19)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.867`
- **Top 5 Performing Values**:
  - `value: 60.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 60.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 60.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 60.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)
  - `value: 60.0000` (Score: 1579, E: 2, C: 8, AE: 501.19)