# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---

## Detailed Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.010`
- **Top 5 Performing Values**:
  - `value: 0.5001` (Score: 1481, E: 2, C: 6, AE: 578.70)
  - `value: 0.5001` (Score: 1481, E: 2, C: 6, AE: 578.70)
  - `value: 0.5001` (Score: 1481, E: 2, C: 6, AE: 578.70)
  - `value: 0.5001` (Score: 1481, E: 2, C: 6, AE: 578.70)
  - `value: 0.5007` (Score: 481, E: 1, C: 6, AE: 578.61)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `-0.328`
- **Top 5 Performing Values**:
  - `value: 0.6534` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.6534` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.6534` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.6534` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.6534` (Score: 1459, E: 2, C: 8, AE: 620.81)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.002`
- **Top 5 Performing Values**:
  - `value: 0.6292` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.6292` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.6292` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.6292` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.6292` (Score: 1459, E: 2, C: 8, AE: 620.81)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.811`
- **Top 5 Performing Values**:
  - `value: 0.6959` (Score: 1523, E: 2, C: 6, AE: 537.13)
  - `value: 0.5959` (Score: 1481, E: 2, C: 6, AE: 578.69)
  - `value: 0.5459` (Score: 1460, E: 2, C: 6, AE: 599.62)
  - `value: 0.4959` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 0.4959` (Score: 1459, E: 2, C: 8, AE: 620.81)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.001`
- **Top 5 Performing Values**:
  - `value: 90.0193` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 90.0193` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 90.0193` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 90.0193` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 90.0193` (Score: 1459, E: 2, C: 8, AE: 620.81)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.862`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 140.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 140.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 140.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 140.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.008`
- **Top 5 Performing Values**:
  - `value: 102.5123` (Score: 1481, E: 2, C: 6, AE: 578.69)
  - `value: 102.5123` (Score: 1481, E: 2, C: 6, AE: 578.69)
  - `value: 102.5123` (Score: 1481, E: 2, C: 6, AE: 578.69)
  - `value: 102.5123` (Score: 1481, E: 2, C: 6, AE: 578.69)
  - `value: 102.5123` (Score: 1481, E: 2, C: 6, AE: 578.69)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.603`
- **Top 5 Performing Values**:
  - `value: 10.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 10.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 10.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 10.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 9.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.066`
- **Top 5 Performing Values**:
  - `value: 0.3242` (Score: 1449, E: 2, C: 7, AE: 620.81)
  - `value: 0.3243` (Score: 1449, E: 2, C: 7, AE: 620.81)
  - `value: 0.3243` (Score: 1449, E: 2, C: 7, AE: 620.81)
  - `value: 0.3243` (Score: 1449, E: 2, C: 7, AE: 620.81)
  - `value: 0.3243` (Score: 1449, E: 2, C: 7, AE: 620.81)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.097`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 1481, E: 2, C: 6, AE: 578.70)
  - `value: 0.6000` (Score: 1481, E: 2, C: 6, AE: 578.70)
  - `value: 0.6000` (Score: 1481, E: 2, C: 6, AE: 578.70)
  - `value: 0.6000` (Score: 1481, E: 2, C: 6, AE: 578.70)
  - `value: 0.6000` (Score: 1481, E: 2, C: 6, AE: 578.70)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.803`
- **Top 5 Performing Values**:
  - `value: 0.4000` (Score: 481, E: 1, C: 6, AE: 578.69)
  - `value: 0.4000` (Score: 481, E: 1, C: 6, AE: 578.69)
  - `value: 0.4000` (Score: 481, E: 1, C: 6, AE: 578.69)
  - `value: 0.4000` (Score: 481, E: 1, C: 6, AE: 578.70)
  - `value: 0.4000` (Score: 481, E: 1, C: 6, AE: 578.70)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.965`
- **Top 5 Performing Values**:
  - `value: 105.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 105.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 105.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 105.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 105.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.957`
- **Top 5 Performing Values**:
  - `value: 100.0391` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 100.0195` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 100.0098` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 100.0049` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 100.0024` (Score: 1459, E: 2, C: 8, AE: 620.81)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.619`
- **Top 5 Performing Values**:
  - `value: 75.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 80.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 75.0000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 77.5000` (Score: 1459, E: 2, C: 8, AE: 620.81)
  - `value: 72.5000` (Score: 1459, E: 2, C: 8, AE: 620.81)