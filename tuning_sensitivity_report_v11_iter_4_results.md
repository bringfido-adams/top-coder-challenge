# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 1587)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $493.03
- **Parameters**: `{'per_diem_long': 90.0570, 'receipt_min_threshold': 10.0000, 'spending_limit_long': 105.0000, 'spending_limit_medium': 100.0000, 'spending_limit_short': 60.0000}`

**Configuration 2 (Score: 1587)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $493.03
- **Parameters**: `{'per_diem_short': 102.5157}`

**Configuration 3 (Score: 1587)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $493.03
- **Parameters**: `{'per_diem_medium': 140.0000}`

**Configuration 4 (Score: 1587)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $493.03
- **Parameters**: `{'per_diem_short': 102.5157}`

**Configuration 5 (Score: 1587)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $493.03
- **Parameters**: `{'per_diem_medium': 140.0000}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **mileage_rate_short**: Sensitivity Score = `452.72`
- **per_diem_short**: Sensitivity Score = `438.71`
- **receipt_pct_short**: Sensitivity Score = `401.70`
- **per_diem_long**: Sensitivity Score = `328.56`
- **mileage_rate_long**: Sensitivity Score = `325.56`
- **receipt_pct_long**: Sensitivity Score = `198.77`
- **overspending_per_diem_multiplier**: Sensitivity Score = `5.40`
- **receipt_min_threshold**: Sensitivity Score = `2.00`
- **spending_limit_long**: Sensitivity Score = `0.68`
- **receipt_pct_medium**: Sensitivity Score = `0.42`
- **mileage_rate_medium**: Sensitivity Score = `0.29`
- **per_diem_medium**: Sensitivity Score = `0.27`
- **spending_limit_medium**: Sensitivity Score = `0.13`
- **spending_limit_short**: Sensitivity Score = `0.01`

### Correlation Matrix

*Not enough data to compute correlations.*

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.031`
- **Top 5 Performing Values**:
  - `value: 0.5030` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.5030` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.5030` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.5030` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.5030` (Score: 1587, E: 2, C: 8, AE: 493.03)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.036`
- **Top 5 Performing Values**:
  - `value: 0.7000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.7000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.7000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.7000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.7000` (Score: 1587, E: 2, C: 8, AE: 493.03)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `-0.013`
- **Top 5 Performing Values**:
  - `value: 0.6292` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.6292` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.6292` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.6292` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.6292` (Score: 1587, E: 2, C: 8, AE: 493.03)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.619`
- **Top 5 Performing Values**:
  - `value: 0.7957` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.7957` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.7957` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.7957` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.7957` (Score: 1587, E: 2, C: 8, AE: 493.04)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.005`
- **Top 5 Performing Values**:
  - `value: 90.0570` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 90.0570` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 90.0570` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 90.0570` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 90.0570` (Score: 1587, E: 2, C: 8, AE: 493.03)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.039`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 140.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 140.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 140.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 140.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.006`
- **Top 5 Performing Values**:
  - `value: 102.5157` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 102.5157` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 102.5157` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 102.5157` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 102.5157` (Score: 1587, E: 2, C: 8, AE: 493.03)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.180`
- **Top 5 Performing Values**:
  - `value: 9.9688` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 9.9999` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 10.0001` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 10.0039` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 10.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.044`
- **Top 5 Performing Values**:
  - `value: 0.3474` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.3474` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.3474` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.3474` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.3474` (Score: 1587, E: 2, C: 8, AE: 493.03)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.048`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.6000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.6000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.6000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.6000` (Score: 1587, E: 2, C: 8, AE: 493.03)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.272`
- **Top 5 Performing Values**:
  - `value: 0.4000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.4000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.4000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.4000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 0.4000` (Score: 587, E: 1, C: 8, AE: 493.03)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.089`
- **Top 5 Performing Values**:
  - `value: 104.9998` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 105.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 105.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 105.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 105.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.019`
- **Top 5 Performing Values**:
  - `value: 100.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 100.0391` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 100.0195` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 100.0098` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 100.0049` (Score: 1587, E: 2, C: 8, AE: 493.03)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.003`
- **Top 5 Performing Values**:
  - `value: 60.0002` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 60.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 60.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 60.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)
  - `value: 60.0000` (Score: 1587, E: 2, C: 8, AE: 493.03)