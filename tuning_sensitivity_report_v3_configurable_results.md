# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 1507)**
- **Performance**: Exact Matches: 2, Close Matches: 4, Avg Error: $532.68
- **Parameters**: `{'overspending_per_diem_multiplier': 0.7757}`

**Configuration 2 (Score: 1507)**
- **Performance**: Exact Matches: 2, Close Matches: 4, Avg Error: $532.68
- **Parameters**: `{'overspending_per_diem_multiplier': 0.7757}`

**Configuration 3 (Score: 1507)**
- **Performance**: Exact Matches: 2, Close Matches: 4, Avg Error: $532.69
- **Parameters**: `{'overspending_per_diem_multiplier': 0.7757}`

**Configuration 4 (Score: 1507)**
- **Performance**: Exact Matches: 2, Close Matches: 4, Avg Error: $532.70
- **Parameters**: `{'overspending_per_diem_multiplier': 0.7757}`

**Configuration 5 (Score: 1507)**
- **Performance**: Exact Matches: 2, Close Matches: 4, Avg Error: $532.72
- **Parameters**: `{'overspending_per_diem_multiplier': 0.7757}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **receipt_pct_short**: Sensitivity Score = `540.40`
- **spending_limit_short**: Sensitivity Score = `457.03`
- **per_diem_short**: Sensitivity Score = `450.36`
- **mileage_rate_short**: Sensitivity Score = `418.82`
- **per_diem_long**: Sensitivity Score = `337.82`
- **mileage_rate_long**: Sensitivity Score = `267.64`
- **receipt_pct_long**: Sensitivity Score = `247.09`
- **per_diem_medium**: Sensitivity Score = `237.50`
- **overspending_per_diem_multiplier**: Sensitivity Score = `210.61`
- **spending_limit_medium**: Sensitivity Score = `205.97`
- **receipt_min_threshold**: Sensitivity Score = `191.90`
- **mileage_rate_medium**: Sensitivity Score = `57.36`
- **spending_limit_long**: Sensitivity Score = `38.56`
- **receipt_pct_medium**: Sensitivity Score = `33.68`

### Correlation Matrix

*Not enough data to compute correlations.*

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.016`
- **Top 5 Performing Values**:
  - `value: 0.4834` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.4834` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.4834` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.4834` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.4834` (Score: 1491, E: 2, C: 6, AE: 568.72)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.159`
- **Top 5 Performing Values**:
  - `value: 0.6265` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6265` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6265` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6265` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6264` (Score: 1491, E: 2, C: 6, AE: 568.72)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.065`
- **Top 5 Performing Values**:
  - `value: 0.6190` (Score: 1481, E: 2, C: 5, AE: 568.71)
  - `value: 0.6190` (Score: 1481, E: 2, C: 5, AE: 568.71)
  - `value: 0.6189` (Score: 1481, E: 2, C: 5, AE: 568.71)
  - `value: 0.6189` (Score: 1481, E: 2, C: 5, AE: 568.72)
  - `value: 0.6189` (Score: 1481, E: 2, C: 5, AE: 568.72)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.792`
- **Top 5 Performing Values**:
  - `value: 0.7757` (Score: 1507, E: 2, C: 4, AE: 532.68)
  - `value: 0.6757` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6757` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6757` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6757` (Score: 1491, E: 2, C: 6, AE: 568.72)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.043`
- **Top 5 Performing Values**:
  - `value: 80.3101` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 80.3101` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 80.3101` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 80.3101` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 80.3101` (Score: 1491, E: 2, C: 6, AE: 568.72)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.637`
- **Top 5 Performing Values**:
  - `value: 115.4577` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 115.4577` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 115.4577` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 115.4577` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 115.4576` (Score: 1491, E: 2, C: 6, AE: 568.72)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.021`
- **Top 5 Performing Values**:
  - `value: 102.5049` (Score: 1491, E: 2, C: 6, AE: 568.71)
  - `value: 102.5049` (Score: 1491, E: 2, C: 6, AE: 568.71)
  - `value: 102.5049` (Score: 1491, E: 2, C: 6, AE: 568.71)
  - `value: 102.5244` (Score: 1481, E: 2, C: 5, AE: 568.71)
  - `value: 102.5147` (Score: 1481, E: 2, C: 5, AE: 568.71)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.325`
- **Top 5 Performing Values**:
  - `value: 9.9688` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 10.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 10.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 10.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 10.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.044`
- **Top 5 Performing Values**:
  - `value: 0.4453` (Score: 1491, E: 2, C: 6, AE: 568.71)
  - `value: 0.4453` (Score: 1491, E: 2, C: 6, AE: 568.71)
  - `value: 0.4453` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.4453` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.4453` (Score: 1491, E: 2, C: 6, AE: 568.72)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.143`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.6000` (Score: 1491, E: 2, C: 6, AE: 568.72)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.061`
- **Top 5 Performing Values**:
  - `value: 0.5278` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.5278` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.5278` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.5278` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 0.5278` (Score: 1491, E: 2, C: 6, AE: 568.72)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.283`
- **Top 5 Performing Values**:
  - `value: 105.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 105.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 105.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 105.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 105.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.680`
- **Top 5 Performing Values**:
  - `value: 125.0781` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 125.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 125.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 125.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 125.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.928`
- **Top 5 Performing Values**:
  - `value: 60.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 60.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 60.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 60.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)
  - `value: 60.0000` (Score: 1491, E: 2, C: 6, AE: 568.72)