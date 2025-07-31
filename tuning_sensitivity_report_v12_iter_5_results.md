# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 1594)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $485.71
- **Parameters**: `{'per_diem_long': 90.1671, 'receipt_min_threshold': 10.0000, 'spending_limit_long': 105.0000, 'spending_limit_medium': 100.0000, 'spending_limit_short': 60.0000}`

**Configuration 2 (Score: 1594)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $485.71
- **Parameters**: `{'per_diem_short': 102.5180}`

**Configuration 3 (Score: 1594)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $485.71
- **Parameters**: `{'per_diem_medium': 140.0000}`

**Configuration 4 (Score: 1594)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $485.71
- **Parameters**: `{'per_diem_short': 102.5180}`

**Configuration 5 (Score: 1594)**
- **Performance**: Exact Matches: 2, Close Matches: 8, Avg Error: $485.71
- **Parameters**: `{'per_diem_medium': 140.0000}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **mileage_rate_short**: Sensitivity Score = `487.40`
- **per_diem_short**: Sensitivity Score = `458.83`
- **per_diem_long**: Sensitivity Score = `380.65`
- **mileage_rate_long**: Sensitivity Score = `360.11`
- **receipt_pct_long**: Sensitivity Score = `184.49`
- **receipt_pct_short**: Sensitivity Score = `26.90`
- **overspending_per_diem_multiplier**: Sensitivity Score = `8.08`
- **receipt_min_threshold**: Sensitivity Score = `2.00`
- **spending_limit_long**: Sensitivity Score = `0.65`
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
- **Sensitivity (Correlation with Score)**: `+0.036`
- **Top 5 Performing Values**:
  - `value: 0.5546` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.5546` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.5546` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.5546` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.5546` (Score: 1594, E: 2, C: 8, AE: 485.71)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.001`
- **Top 5 Performing Values**:
  - `value: 0.7000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.7000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.7000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.7000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.7000` (Score: 1594, E: 2, C: 8, AE: 485.71)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `-0.011`
- **Top 5 Performing Values**:
  - `value: 0.6292` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.6292` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.6292` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.6292` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.6292` (Score: 1594, E: 2, C: 8, AE: 485.71)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.021`
- **Top 5 Performing Values**:
  - `value: 0.7957` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.7957` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.7957` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.7957` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.7957` (Score: 1594, E: 2, C: 8, AE: 485.72)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.006`
- **Top 5 Performing Values**:
  - `value: 90.1671` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 90.1671` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 90.1671` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 90.1671` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 90.1671` (Score: 1594, E: 2, C: 8, AE: 485.71)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.001`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 140.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 140.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 140.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 140.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.005`
- **Top 5 Performing Values**:
  - `value: 102.5180` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 102.5180` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 102.5180` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 102.5180` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 102.5180` (Score: 1594, E: 2, C: 8, AE: 485.71)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.006`
- **Top 5 Performing Values**:
  - `value: 9.9688` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 9.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 9.9961` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 9.5000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 9.7500` (Score: 1594, E: 2, C: 8, AE: 485.71)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.055`
- **Top 5 Performing Values**:
  - `value: 0.3376` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.3376` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.3376` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.3376` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.3376` (Score: 1594, E: 2, C: 8, AE: 485.71)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.002`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.6000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.6000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.6000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 0.6000` (Score: 1594, E: 2, C: 8, AE: 485.71)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.060`
- **Top 5 Performing Values**:
  - `value: 0.4000` (Score: 594, E: 1, C: 8, AE: 485.71)
  - `value: 0.4000` (Score: 594, E: 1, C: 8, AE: 485.71)
  - `value: 0.4000` (Score: 594, E: 1, C: 8, AE: 485.71)
  - `value: 0.4000` (Score: 594, E: 1, C: 8, AE: 485.71)
  - `value: 0.4000` (Score: 594, E: 1, C: 8, AE: 485.71)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 104.9998` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 105.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 105.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 105.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 105.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.001`
- **Top 5 Performing Values**:
  - `value: 100.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 100.0391` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 100.0195` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 100.0098` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 100.0049` (Score: 1594, E: 2, C: 8, AE: 485.71)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.000`
- **Top 5 Performing Values**:
  - `value: 60.0002` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 60.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 60.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 60.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)
  - `value: 60.0000` (Score: 1594, E: 2, C: 8, AE: 485.71)