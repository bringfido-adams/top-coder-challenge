# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 1556)**
- **Performance**: Exact Matches: 2, Close Matches: 5, Avg Error: $494.17
- **Parameters**: `{'per_diem_long': 90.1588, 'spending_limit_medium': 100.0000, 'spending_limit_short': 60.0000}`

**Configuration 2 (Score: 1556)**
- **Performance**: Exact Matches: 2, Close Matches: 5, Avg Error: $494.17
- **Parameters**: `{'per_diem_short': 101.2721}`

**Configuration 3 (Score: 1556)**
- **Performance**: Exact Matches: 2, Close Matches: 5, Avg Error: $494.17
- **Parameters**: `{'per_diem_short': 101.2721}`

**Configuration 4 (Score: 1556)**
- **Performance**: Exact Matches: 2, Close Matches: 5, Avg Error: $494.17
- **Parameters**: `{'per_diem_long': 90.1588}`

**Configuration 5 (Score: 1556)**
- **Performance**: Exact Matches: 2, Close Matches: 5, Avg Error: $494.17
- **Parameters**: `{'receipt_pct_short': 0.4675}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `501.48`
- **per_diem_short**: Sensitivity Score = `453.11`
- **mileage_rate_short**: Sensitivity Score = `366.54`
- **per_diem_long**: Sensitivity Score = `330.24`
- **receipt_pct_long**: Sensitivity Score = `293.75`
- **mileage_rate_long**: Sensitivity Score = `288.96`
- **receipt_pct_short**: Sensitivity Score = `61.02`
- **receipt_min_threshold**: Sensitivity Score = `4.43`
- **spending_limit_long**: Sensitivity Score = `0.69`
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
- **Sensitivity (Correlation with Score)**: `-0.268`
- **Top 5 Performing Values**:
  - `value: 0.4929` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.4929` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.4929` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.4929` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.4929` (Score: 1556, E: 2, C: 5, AE: 494.18)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.001`
- **Top 5 Performing Values**:
  - `value: 0.7000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.7000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.7000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.7000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.7000` (Score: 1556, E: 2, C: 5, AE: 494.18)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.035`
- **Top 5 Performing Values**:
  - `value: 0.6479` (Score: 1546, E: 2, C: 4, AE: 494.17)
  - `value: 0.6479` (Score: 1546, E: 2, C: 4, AE: 494.17)
  - `value: 0.6479` (Score: 1546, E: 2, C: 4, AE: 494.17)
  - `value: 0.6479` (Score: 1546, E: 2, C: 4, AE: 494.17)
  - `value: 0.6479` (Score: 1546, E: 2, C: 4, AE: 494.17)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.127`
- **Top 5 Performing Values**:
  - `value: 0.7957` (Score: 1556, E: 2, C: 5, AE: 494.18)
  - `value: 0.7957` (Score: 1556, E: 2, C: 5, AE: 494.18)
  - `value: 0.7957` (Score: 1556, E: 2, C: 5, AE: 494.18)
  - `value: 0.7957` (Score: 1556, E: 2, C: 5, AE: 494.18)
  - `value: 0.7957` (Score: 1556, E: 2, C: 5, AE: 494.19)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.012`
- **Top 5 Performing Values**:
  - `value: 90.1588` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 90.1588` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 90.1588` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 90.1588` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 90.1588` (Score: 1556, E: 2, C: 5, AE: 494.17)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.001`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 140.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 140.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 140.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 140.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.015`
- **Top 5 Performing Values**:
  - `value: 101.2721` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 101.2721` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 101.2721` (Score: 1546, E: 2, C: 4, AE: 494.17)
  - `value: 101.2721` (Score: 1546, E: 2, C: 4, AE: 494.17)
  - `value: 101.2721` (Score: 1546, E: 2, C: 4, AE: 494.17)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.030`
- **Top 5 Performing Values**:
  - `value: 12.0312` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 12.0001` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 11.9999` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 12.0001` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 11.9999` (Score: 1556, E: 2, C: 5, AE: 494.17)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.011`
- **Top 5 Performing Values**:
  - `value: 0.3621` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.3621` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.3621` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.3621` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.3621` (Score: 1556, E: 2, C: 5, AE: 494.17)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.001`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.6000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.6000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.6000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.6000` (Score: 1556, E: 2, C: 5, AE: 494.17)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.203`
- **Top 5 Performing Values**:
  - `value: 0.4675` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.4675` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.4675` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.4675` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 0.4675` (Score: 1556, E: 2, C: 5, AE: 494.17)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.002`
- **Top 5 Performing Values**:
  - `value: 104.9998` (Score: 1556, E: 2, C: 5, AE: 494.18)
  - `value: 105.0000` (Score: 1556, E: 2, C: 5, AE: 494.18)
  - `value: 105.0000` (Score: 1556, E: 2, C: 5, AE: 494.18)
  - `value: 105.0000` (Score: 1556, E: 2, C: 5, AE: 494.18)
  - `value: 105.0000` (Score: 1556, E: 2, C: 5, AE: 494.18)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.000`
- **Top 5 Performing Values**:
  - `value: 100.0195` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 100.0391` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 100.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 100.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 100.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.000`
- **Top 5 Performing Values**:
  - `value: 60.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 60.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 60.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 60.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)
  - `value: 60.0000` (Score: 1556, E: 2, C: 5, AE: 494.17)