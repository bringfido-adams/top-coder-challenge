# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 2486)**
- **Performance**: Exact Matches: 3, Close Matches: 10, Avg Error: $614.34
- **Parameters**: `{'per_diem_long': 90.0220, 'receipt_min_threshold': 10.0000, 'spending_limit_long': 105.0000, 'spending_limit_medium': 100.0000, 'spending_limit_short': 75.0000}`

**Configuration 2 (Score: 2486)**
- **Performance**: Exact Matches: 3, Close Matches: 10, Avg Error: $614.34
- **Parameters**: `{'per_diem_short': 102.5056}`

**Configuration 3 (Score: 2486)**
- **Performance**: Exact Matches: 3, Close Matches: 10, Avg Error: $614.34
- **Parameters**: `{'per_diem_medium': 135.0520}`

**Configuration 4 (Score: 2486)**
- **Performance**: Exact Matches: 3, Close Matches: 10, Avg Error: $614.34
- **Parameters**: `{'per_diem_short': 102.5056}`

**Configuration 5 (Score: 2486)**
- **Performance**: Exact Matches: 3, Close Matches: 10, Avg Error: $614.34
- **Parameters**: `{'per_diem_medium': 135.0520}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **per_diem_short**: Sensitivity Score = `805.45`
- **mileage_rate_short**: Sensitivity Score = `787.75`
- **per_diem_long**: Sensitivity Score = `363.69`
- **overspending_per_diem_multiplier**: Sensitivity Score = `338.60`
- **mileage_rate_medium**: Sensitivity Score = `317.14`
- **receipt_pct_long**: Sensitivity Score = `299.95`
- **mileage_rate_long**: Sensitivity Score = `195.68`
- **per_diem_medium**: Sensitivity Score = `151.11`
- **receipt_pct_short**: Sensitivity Score = `32.02`
- **receipt_min_threshold**: Sensitivity Score = `2.00`
- **spending_limit_long**: Sensitivity Score = `1.08`
- **receipt_pct_medium**: Sensitivity Score = `0.42`
- **spending_limit_medium**: Sensitivity Score = `0.05`
- **spending_limit_short**: Sensitivity Score = `0.00`

### Correlation Matrix

*Not enough data to compute correlations.*

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.008`
- **Top 5 Performing Values**:
  - `value: 0.5001` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5001` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5001` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5001` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5001` (Score: 2486, E: 3, C: 10, AE: 614.35)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.873`
- **Top 5 Performing Values**:
  - `value: 0.6976` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.6976` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.6976` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.6976` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.6976` (Score: 2486, E: 3, C: 10, AE: 614.35)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `-0.007`
- **Top 5 Performing Values**:
  - `value: 0.6129` (Score: 2476, E: 3, C: 9, AE: 614.34)
  - `value: 0.6129` (Score: 2476, E: 3, C: 9, AE: 614.34)
  - `value: 0.6129` (Score: 2476, E: 3, C: 9, AE: 614.34)
  - `value: 0.6129` (Score: 2476, E: 3, C: 9, AE: 614.34)
  - `value: 0.6129` (Score: 2476, E: 3, C: 9, AE: 614.35)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.085`
- **Top 5 Performing Values**:
  - `value: 0.5085` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5085` (Score: 2486, E: 3, C: 10, AE: 614.35)
  - `value: 0.5085` (Score: 2486, E: 3, C: 10, AE: 614.35)
  - `value: 0.5085` (Score: 2486, E: 3, C: 10, AE: 614.35)
  - `value: 0.5085` (Score: 2486, E: 3, C: 10, AE: 614.35)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 90.0220` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 90.0220` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 90.0220` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 90.0220` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 90.0220` (Score: 2486, E: 3, C: 10, AE: 614.34)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.611`
- **Top 5 Performing Values**:
  - `value: 135.0520` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 135.0520` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 135.0520` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 135.0520` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 135.0519` (Score: 2486, E: 3, C: 10, AE: 614.34)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.100`
- **Top 5 Performing Values**:
  - `value: 102.5056` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 102.5056` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 102.5056` (Score: 2476, E: 3, C: 9, AE: 614.34)
  - `value: 102.5056` (Score: 2476, E: 3, C: 9, AE: 614.34)
  - `value: 102.5056` (Score: 2476, E: 3, C: 9, AE: 614.34)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.004`
- **Top 5 Performing Values**:
  - `value: 9.9688` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 10.0156` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 9.9844` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 9.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 9.5000` (Score: 2486, E: 3, C: 10, AE: 614.34)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.059`
- **Top 5 Performing Values**:
  - `value: 0.3242` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.3242` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.3242` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.3242` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.3242` (Score: 2486, E: 3, C: 10, AE: 614.34)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.002`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.6000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.6000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.6000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.6000` (Score: 2486, E: 3, C: 10, AE: 614.34)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.011`
- **Top 5 Performing Values**:
  - `value: 0.5133` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5133` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5133` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5133` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 0.5134` (Score: 2486, E: 3, C: 10, AE: 614.34)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.004`
- **Top 5 Performing Values**:
  - `value: 104.9998` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 105.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 105.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 105.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 105.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.000`
- **Top 5 Performing Values**:
  - `value: 100.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 100.0391` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 100.0195` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 100.0098` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 100.0049` (Score: 2486, E: 3, C: 10, AE: 614.34)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.000`
- **Top 5 Performing Values**:
  - `value: 74.6875` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 75.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 75.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 75.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)
  - `value: 75.0000` (Score: 2486, E: 3, C: 10, AE: 614.34)