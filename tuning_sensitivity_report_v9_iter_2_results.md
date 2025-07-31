# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 579)**
- **Performance**: Exact Matches: 1, Close Matches: 8, Avg Error: $501.04
- **Parameters**: `{'per_diem_long': 90.0299, 'receipt_min_threshold': 10.0000, 'spending_limit_long': 105.0000, 'spending_limit_medium': 100.0000, 'spending_limit_short': 60.0000}`

**Configuration 2 (Score: 579)**
- **Performance**: Exact Matches: 1, Close Matches: 8, Avg Error: $501.04
- **Parameters**: `{'per_diem_short': 102.5127}`

**Configuration 3 (Score: 579)**
- **Performance**: Exact Matches: 1, Close Matches: 8, Avg Error: $501.04
- **Parameters**: `{'per_diem_medium': 140.0000}`

**Configuration 4 (Score: 579)**
- **Performance**: Exact Matches: 1, Close Matches: 8, Avg Error: $501.04
- **Parameters**: `{'per_diem_short': 102.5127}`

**Configuration 5 (Score: 579)**
- **Performance**: Exact Matches: 1, Close Matches: 8, Avg Error: $501.04
- **Parameters**: `{'per_diem_medium': 140.0000}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **receipt_pct_short**: Sensitivity Score = `518.25`
- **mileage_rate_short**: Sensitivity Score = `498.42`
- **per_diem_short**: Sensitivity Score = `470.70`
- **overspending_per_diem_multiplier**: Sensitivity Score = `9.42`
- **receipt_pct_long**: Sensitivity Score = `7.70`
- **per_diem_long**: Sensitivity Score = `7.20`
- **mileage_rate_long**: Sensitivity Score = `6.18`
- **mileage_rate_medium**: Sensitivity Score = `4.65`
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
- **Sensitivity (Correlation with Score)**: `+0.407`
- **Top 5 Performing Values**:
  - `value: 0.5011` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.5011` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.5011` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.5011` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.5011` (Score: 579, E: 1, C: 8, AE: 501.04)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.054`
- **Top 5 Performing Values**:
  - `value: 0.6550` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6550` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6550` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6550` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6550` (Score: 579, E: 1, C: 8, AE: 501.04)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 0.6292` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6292` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6292` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6292` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6292` (Score: 579, E: 1, C: 8, AE: 501.04)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.728`
- **Top 5 Performing Values**:
  - `value: 0.7814` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.7814` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.7814` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.7814` (Score: 579, E: 1, C: 8, AE: 501.05)
  - `value: 0.7814` (Score: 579, E: 1, C: 8, AE: 501.05)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.090`
- **Top 5 Performing Values**:
  - `value: 90.0299` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 90.0299` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 90.0299` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 90.0299` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 90.0299` (Score: 579, E: 1, C: 8, AE: 501.04)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.816`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 140.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 140.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 140.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 140.0000` (Score: 579, E: 1, C: 8, AE: 501.04)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.006`
- **Top 5 Performing Values**:
  - `value: 102.5127` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 102.5127` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 102.5127` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 102.5127` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 102.5127` (Score: 579, E: 1, C: 8, AE: 501.04)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.603`
- **Top 5 Performing Values**:
  - `value: 9.9688` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 10.0156` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 9.9375` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 10.0625` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 9.8750` (Score: 579, E: 1, C: 8, AE: 501.04)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.234`
- **Top 5 Performing Values**:
  - `value: 0.3241` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.3241` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.3241` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.3241` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.3241` (Score: 579, E: 1, C: 8, AE: 501.04)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-1.000`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.6000` (Score: 579, E: 1, C: 8, AE: 501.04)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.447`
- **Top 5 Performing Values**:
  - `value: 0.4000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.4000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.4000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.4000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 0.4000` (Score: 579, E: 1, C: 8, AE: 501.04)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.962`
- **Top 5 Performing Values**:
  - `value: 104.9998` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 105.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 105.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 105.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 105.0000` (Score: 579, E: 1, C: 8, AE: 501.04)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.970`
- **Top 5 Performing Values**:
  - `value: 100.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 100.0391` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 100.0195` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 100.0098` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 100.0049` (Score: 579, E: 1, C: 8, AE: 501.04)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.845`
- **Top 5 Performing Values**:
  - `value: 60.0002` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 60.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 60.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 60.0000` (Score: 579, E: 1, C: 8, AE: 501.04)
  - `value: 60.0000` (Score: 579, E: 1, C: 8, AE: 501.04)