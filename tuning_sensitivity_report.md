# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---

## Detailed Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `-0.399`
- **Top 5 Performing Values**:
  - `value: 0.5028` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.5028` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.5028` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.5028` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.5028` (Score: 1476, E: 2, C: 11, AE: 633.60)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.120`
- **Top 5 Performing Values**:
  - `value: 0.6228` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.6228` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.6228` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.6228` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.6228` (Score: 1476, E: 2, C: 11, AE: 633.60)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.064`
- **Top 5 Performing Values**:
  - `value: 0.6191` (Score: 1466, E: 2, C: 10, AE: 633.58)
  - `value: 0.6190` (Score: 1466, E: 2, C: 10, AE: 633.59)
  - `value: 0.6190` (Score: 1466, E: 2, C: 10, AE: 633.59)
  - `value: 0.6189` (Score: 1466, E: 2, C: 10, AE: 633.60)
  - `value: 0.6189` (Score: 1466, E: 2, C: 10, AE: 633.60)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `-0.090`
- **Top 5 Performing Values**:
  - `value: 0.5832` (Score: 1482, E: 2, C: 8, AE: 597.77)
  - `value: 0.4832` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.4832` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.4832` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.4832` (Score: 1476, E: 2, C: 11, AE: 633.60)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.072`
- **Top 5 Performing Values**:
  - `value: 81.6064` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 81.6064` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 81.6064` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 81.6064` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 81.6064` (Score: 1476, E: 2, C: 11, AE: 633.60)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.360`
- **Top 5 Performing Values**:
  - `value: 100.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 100.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 100.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 100.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 100.0000` (Score: 1466, E: 2, C: 10, AE: 633.60)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.028`
- **Top 5 Performing Values**:
  - `value: 102.6311` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 102.6311` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 102.6311` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 102.6311` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 102.6311` (Score: 1476, E: 2, C: 11, AE: 633.60)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.004`
- **Top 5 Performing Values**:
  - `value: 10.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 10.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 10.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 10.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 9.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.278`
- **Top 5 Performing Values**:
  - `value: 0.3000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.3125` (Score: 1457, E: 2, C: 9, AE: 633.41)
  - `value: 0.3008` (Score: 476, E: 1, C: 11, AE: 633.58)
  - `value: 0.3004` (Score: 476, E: 1, C: 11, AE: 633.59)
  - `value: 0.3002` (Score: 476, E: 1, C: 11, AE: 633.59)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.145`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 1466, E: 2, C: 10, AE: 633.60)
  - `value: 0.6000` (Score: 1466, E: 2, C: 10, AE: 633.60)
  - `value: 0.6000` (Score: 1466, E: 2, C: 10, AE: 633.60)
  - `value: 0.6000` (Score: 1466, E: 2, C: 10, AE: 633.60)
  - `value: 0.6000` (Score: 1466, E: 2, C: 10, AE: 633.60)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.091`
- **Top 5 Performing Values**:
  - `value: 0.4491` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.4491` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.4491` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.4491` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 0.4491` (Score: 1476, E: 2, C: 11, AE: 633.60)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.262`
- **Top 5 Performing Values**:
  - `value: 105.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 105.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 105.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 105.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 105.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.173`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 140.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 139.8438` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 139.9219` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 139.9609` (Score: 1476, E: 2, C: 11, AE: 633.60)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.000`
- **Top 5 Performing Values**:
  - `value: 75.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 75.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 75.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 75.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)
  - `value: 75.0000` (Score: 1476, E: 2, C: 11, AE: 633.60)