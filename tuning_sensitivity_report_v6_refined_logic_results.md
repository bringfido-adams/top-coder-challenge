# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 2579)**
- **Performance**: Exact Matches: 3, Close Matches: 8, Avg Error: $500.84
- **Parameters**: `{'receipt_min_threshold': 10.0000, 'spending_limit_long': 105.0000, 'spending_limit_medium': 100.0000, 'spending_limit_short': 60.0000}`

**Configuration 2 (Score: 2579)**
- **Performance**: Exact Matches: 3, Close Matches: 8, Avg Error: $500.84
- **Parameters**: `{'per_diem_short': 102.5123}`

**Configuration 3 (Score: 2579)**
- **Performance**: Exact Matches: 3, Close Matches: 8, Avg Error: $500.84
- **Parameters**: `{'per_diem_medium': 140.0000}`

**Configuration 4 (Score: 2579)**
- **Performance**: Exact Matches: 3, Close Matches: 8, Avg Error: $500.84
- **Parameters**: `{'per_diem_short': 102.5123}`

**Configuration 5 (Score: 2579)**
- **Performance**: Exact Matches: 3, Close Matches: 8, Avg Error: $500.84
- **Parameters**: `{'per_diem_medium': 140.0000}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **mileage_rate_short**: Sensitivity Score = `909.66`
- **per_diem_short**: Sensitivity Score = `855.44`
- **per_diem_long**: Sensitivity Score = `490.74`
- **overspending_per_diem_multiplier**: Sensitivity Score = `382.07`
- **receipt_pct_long**: Sensitivity Score = `314.85`
- **mileage_rate_long**: Sensitivity Score = `288.68`
- **spending_limit_short**: Sensitivity Score = `233.82`
- **mileage_rate_medium**: Sensitivity Score = `57.42`
- **receipt_pct_short**: Sensitivity Score = `5.02`
- **receipt_min_threshold**: Sensitivity Score = `2.00`
- **per_diem_medium**: Sensitivity Score = `1.85`
- **spending_limit_long**: Sensitivity Score = `0.70`
- **receipt_pct_medium**: Sensitivity Score = `0.42`
- **spending_limit_medium**: Sensitivity Score = `0.12`

### Correlation Matrix

*Not enough data to compute correlations.*

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.010`
- **Top 5 Performing Values**:
  - `value: 0.5001` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.5001` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.5001` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.5001` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.5007` (Score: 1579, E: 2, C: 8, AE: 500.75)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `-0.242`
- **Top 5 Performing Values**:
  - `value: 0.6809` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6809` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6809` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6809` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6808` (Score: 2579, E: 3, C: 8, AE: 500.84)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 0.6292` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6292` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6292` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6292` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6292` (Score: 2579, E: 3, C: 8, AE: 500.84)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.105`
- **Top 5 Performing Values**:
  - `value: 0.7781` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.7781` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.7781` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.7781` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.7781` (Score: 2579, E: 3, C: 8, AE: 500.85)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 90.0193` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 90.0193` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 90.0193` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 90.0193` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 90.0193` (Score: 2579, E: 3, C: 8, AE: 500.84)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.416`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 140.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 140.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 140.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 140.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.004`
- **Top 5 Performing Values**:
  - `value: 102.5123` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 102.5123` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 102.5123` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 102.5123` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 102.5123` (Score: 2579, E: 3, C: 8, AE: 500.84)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.007`
- **Top 5 Performing Values**:
  - `value: 10.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 10.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 10.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 10.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 9.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.055`
- **Top 5 Performing Values**:
  - `value: 0.3242` (Score: 2569, E: 3, C: 7, AE: 500.84)
  - `value: 0.3243` (Score: 2569, E: 3, C: 7, AE: 500.84)
  - `value: 0.3243` (Score: 2569, E: 3, C: 7, AE: 500.84)
  - `value: 0.3243` (Score: 2569, E: 3, C: 7, AE: 500.84)
  - `value: 0.3243` (Score: 2569, E: 3, C: 7, AE: 500.84)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.002`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 0.6000` (Score: 2579, E: 3, C: 8, AE: 500.84)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.029`
- **Top 5 Performing Values**:
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 500.84)
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 500.84)
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 500.84)
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 500.84)
  - `value: 0.4000` (Score: 1579, E: 2, C: 8, AE: 500.84)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.405`
- **Top 5 Performing Values**:
  - `value: 105.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 105.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 105.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 105.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 105.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.001`
- **Top 5 Performing Values**:
  - `value: 100.0391` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 100.0195` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 100.0098` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 100.0049` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 100.0024` (Score: 2579, E: 3, C: 8, AE: 500.84)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.928`
- **Top 5 Performing Values**:
  - `value: 60.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 60.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 60.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 60.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)
  - `value: 60.0000` (Score: 2579, E: 3, C: 8, AE: 500.84)