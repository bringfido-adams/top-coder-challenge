# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 1568)**
- **Performance**: Exact Matches: 2, Close Matches: 6, Avg Error: $491.55
- **Parameters**: `{'per_diem_long': 90.5151, 'receipt_min_threshold': 10.0000, 'spending_limit_long': 105.0000, 'spending_limit_medium': 100.0000, 'spending_limit_short': 60.0000}`

**Configuration 2 (Score: 1568)**
- **Performance**: Exact Matches: 2, Close Matches: 6, Avg Error: $491.55
- **Parameters**: `{'per_diem_short': 102.5156}`

**Configuration 3 (Score: 1568)**
- **Performance**: Exact Matches: 2, Close Matches: 6, Avg Error: $491.55
- **Parameters**: `{'per_diem_medium': 140.0000}`

**Configuration 4 (Score: 1568)**
- **Performance**: Exact Matches: 2, Close Matches: 6, Avg Error: $491.55
- **Parameters**: `{'per_diem_short': 102.5156}`

**Configuration 5 (Score: 1568)**
- **Performance**: Exact Matches: 2, Close Matches: 6, Avg Error: $491.55
- **Parameters**: `{'per_diem_medium': 140.0000}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **per_diem_short**: Sensitivity Score = `483.82`
- **receipt_pct_short**: Sensitivity Score = `481.36`
- **mileage_rate_short**: Sensitivity Score = `453.10`
- **mileage_rate_long**: Sensitivity Score = `278.95`
- **receipt_pct_long**: Sensitivity Score = `248.03`
- **per_diem_long**: Sensitivity Score = `158.08`
- **overspending_per_diem_multiplier**: Sensitivity Score = `5.28`
- **receipt_min_threshold**: Sensitivity Score = `2.00`
- **spending_limit_long**: Sensitivity Score = `0.67`
- **mileage_rate_medium**: Sensitivity Score = `0.44`
- **receipt_pct_medium**: Sensitivity Score = `0.42`
- **per_diem_medium**: Sensitivity Score = `0.27`
- **spending_limit_medium**: Sensitivity Score = `0.13`
- **spending_limit_short**: Sensitivity Score = `0.01`

### Correlation Matrix

*Not enough data to compute correlations.*

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.004`
- **Top 5 Performing Values**:
  - `value: 0.5023` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.5023` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.5023` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.5023` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.5023` (Score: 1568, E: 2, C: 6, AE: 491.55)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.147`
- **Top 5 Performing Values**:
  - `value: 0.7000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.7000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.7000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.7000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.7000` (Score: 1568, E: 2, C: 6, AE: 491.55)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `-0.012`
- **Top 5 Performing Values**:
  - `value: 0.6292` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.6292` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.6292` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.6292` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.6292` (Score: 1568, E: 2, C: 6, AE: 491.55)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.778`
- **Top 5 Performing Values**:
  - `value: 0.7957` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.7957` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.7957` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.7957` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.7957` (Score: 1568, E: 2, C: 6, AE: 491.56)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.002`
- **Top 5 Performing Values**:
  - `value: 90.5151` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 90.5151` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 90.5151` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 90.5151` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 90.5151` (Score: 1568, E: 2, C: 6, AE: 491.55)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.073`
- **Top 5 Performing Values**:
  - `value: 140.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 140.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 140.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 140.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 140.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.005`
- **Top 5 Performing Values**:
  - `value: 102.5156` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 102.5156` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 102.5156` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 102.5156` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 102.5156` (Score: 1568, E: 2, C: 6, AE: 491.55)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.282`
- **Top 5 Performing Values**:
  - `value: 9.9688` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 10.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 10.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 10.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 10.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.079`
- **Top 5 Performing Values**:
  - `value: 0.3237` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.3237` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.3237` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.3237` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.3237` (Score: 1568, E: 2, C: 6, AE: 491.55)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.091`
- **Top 5 Performing Values**:
  - `value: 0.6000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.6000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.6000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.6000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.6000` (Score: 1568, E: 2, C: 6, AE: 491.55)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.399`
- **Top 5 Performing Values**:
  - `value: 0.4000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.4000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.4000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.4000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 0.4000` (Score: 1568, E: 2, C: 6, AE: 491.55)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.169`
- **Top 5 Performing Values**:
  - `value: 105.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 105.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 105.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 105.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 105.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.035`
- **Top 5 Performing Values**:
  - `value: 100.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 100.0002` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 100.0098` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 100.0195` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 100.0391` (Score: 1568, E: 2, C: 6, AE: 491.55)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.005`
- **Top 5 Performing Values**:
  - `value: 60.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 60.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 60.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 60.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)
  - `value: 60.0000` (Score: 1568, E: 2, C: 6, AE: 491.55)