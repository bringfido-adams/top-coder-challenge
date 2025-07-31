# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 2600)**
- **Performance**: Exact Matches: 3, Close Matches: 9, Avg Error: $490.09
- **Parameters**: `{'per_diem_long': 90.1678, 'receipt_min_threshold': 10.0000, 'spending_limit_long': 105.0000, 'spending_limit_medium': 100.0000, 'spending_limit_short': 60.0000}`

**Configuration 2 (Score: 2600)**
- **Performance**: Exact Matches: 3, Close Matches: 9, Avg Error: $490.09
- **Parameters**: `{'per_diem_short': 97.9093}`

**Configuration 3 (Score: 2600)**
- **Performance**: Exact Matches: 3, Close Matches: 9, Avg Error: $490.09
- **Parameters**: `{'per_diem_medium': 140.0000}`

**Configuration 4 (Score: 2600)**
- **Performance**: Exact Matches: 3, Close Matches: 9, Avg Error: $490.09
- **Parameters**: `{'per_diem_short': 97.9093}`

**Configuration 5 (Score: 2600)**
- **Performance**: Exact Matches: 3, Close Matches: 9, Avg Error: $490.09
- **Parameters**: `{'per_diem_medium': 140.0000}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **per_diem_short**: Sensitivity Score = `850.15`
- **per_diem_long**: Sensitivity Score = `601.41`
- **receipt_pct_short**: Sensitivity Score = `552.13`
- **mileage_rate_long**: Sensitivity Score = `493.49`
- **mileage_rate_short**: Sensitivity Score = `490.14`
- **receipt_min_threshold**: Sensitivity Score = `439.77`
- **receipt_pct_long**: Sensitivity Score = `395.13`
- **overspending_per_diem_multiplier**: Sensitivity Score = `307.72`
- **mileage_rate_medium**: Sensitivity Score = `5.04`
- **per_diem_medium**: Sensitivity Score = `3.43`
- **spending_limit_long**: Sensitivity Score = `0.67`
- **receipt_pct_medium**: Sensitivity Score = `0.42`
- **spending_limit_medium**: Sensitivity Score = `0.13`
- **spending_limit_short**: Sensitivity Score = `0.01`

### Correlation Matrix

*Not enough data to compute correlations.*

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.090`
- **Top 5 Performing Values**:
  - `value: 0.5545` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.5545` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.5545` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.5545` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.5545` (Score: 2600, E: 3, C: 9, AE: 490.09)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 0.7000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.7000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.7000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.7000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.7000` (Score: 2600, E: 3, C: 9, AE: 490.09)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.289`
- **Top 5 Performing Values**:
  - `value: 0.6479` (Score: 1600, E: 2, C: 9, AE: 490.09)
  - `value: 0.6479` (Score: 1600, E: 2, C: 9, AE: 490.09)
  - `value: 0.6479` (Score: 1600, E: 2, C: 9, AE: 490.09)
  - `value: 0.6479` (Score: 1600, E: 2, C: 9, AE: 490.09)
  - `value: 0.6479` (Score: 1600, E: 2, C: 9, AE: 490.09)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.079`
- **Top 5 Performing Values**:
  - `value: 0.7842` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.7842` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.7842` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.7842` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.7842` (Score: 2600, E: 3, C: 9, AE: 490.10)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.002`
- **Top 5 Performing Values**:
  - `value: 90.1678` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 90.1678` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 90.1678` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 90.1678` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 90.1678` (Score: 2600, E: 3, C: 9, AE: 490.09)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 140.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 140.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 140.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 140.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.535`
- **Top 5 Performing Values**:
  - `value: 97.9093` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 97.9093` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 97.9093` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 97.9094` (Score: 2590, E: 3, C: 8, AE: 490.09)
  - `value: 97.9094` (Score: 2590, E: 3, C: 8, AE: 490.09)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.466`
- **Top 5 Performing Values**:
  - `value: 9.9375` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 10.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 10.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 10.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 10.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.027`
- **Top 5 Performing Values**:
  - `value: 0.3376` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.3376` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.3376` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.3376` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.3376` (Score: 2600, E: 3, C: 9, AE: 490.09)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.000`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.6000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.6000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.6000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.6000` (Score: 2600, E: 3, C: 9, AE: 490.09)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.249`
- **Top 5 Performing Values**:
  - `value: 0.4409` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.4409` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.4409` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.4409` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 0.4409` (Score: 2600, E: 3, C: 9, AE: 490.09)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.001`
- **Top 5 Performing Values**:
  - `value: 104.9998` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 105.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 105.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 105.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 105.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.000`
- **Top 5 Performing Values**:
  - `value: 100.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 100.0391` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 100.0195` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 100.0098` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 100.0049` (Score: 2600, E: 3, C: 9, AE: 490.09)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.000`
- **Top 5 Performing Values**:
  - `value: 60.0002` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 60.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 60.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 60.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)
  - `value: 60.0000` (Score: 2600, E: 3, C: 9, AE: 490.09)