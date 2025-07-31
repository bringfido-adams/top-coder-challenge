# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: -334)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $334.02
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.1450, 'mileage_rate_long': 0.6099, 'mileage_rate_medium': 0.7451, 'mileage_rate_short': 0.6174, 'overspending_per_diem_multiplier': 1.1365, 'per_diem_long': 101.1210, 'per_diem_medium': 128.9970, 'per_diem_short': 99.9256, 'receipt_min_threshold': 11.7695, 'receipt_pct_long': 0.1773, 'receipt_pct_medium': 0.8255, 'receipt_pct_short': 0.3714, 'spending_limit_long': 96.3066, 'spending_limit_medium': 80.8293, 'spending_limit_short': 57.8359}`

**Configuration 2 (Score: -338)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $357.85
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.1415, 'mileage_rate_long': 0.7298, 'mileage_rate_medium': 0.4710, 'mileage_rate_short': 0.8771, 'overspending_per_diem_multiplier': 1.1418, 'per_diem_long': 95.6451, 'per_diem_medium': 116.8181, 'per_diem_short': 119.1563, 'receipt_min_threshold': 8.4934, 'receipt_pct_long': 0.3872, 'receipt_pct_medium': 0.6777, 'receipt_pct_short': 0.4941, 'spending_limit_long': 90.2500, 'spending_limit_medium': 91.2676, 'spending_limit_short': 55.9163}`

**Configuration 3 (Score: -340)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $349.73
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.0996, 'mileage_rate_long': 0.3330, 'mileage_rate_medium': 0.7900, 'mileage_rate_short': 0.4947, 'overspending_per_diem_multiplier': 1.1898, 'per_diem_long': 104.2959, 'per_diem_medium': 136.5218, 'per_diem_short': 114.4461, 'receipt_min_threshold': 8.9037, 'receipt_pct_long': 0.4244, 'receipt_pct_medium': 0.3992, 'receipt_pct_short': 0.5868, 'spending_limit_long': 120.3270, 'spending_limit_medium': 105.0928, 'spending_limit_short': 69.4512}`

**Configuration 4 (Score: -343)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $383.18
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.0548, 'mileage_rate_long': 0.6897, 'mileage_rate_medium': 1.0406, 'mileage_rate_short': 0.5487, 'overspending_per_diem_multiplier': 1.0426, 'per_diem_long': 85.0654, 'per_diem_medium': 145.9818, 'per_diem_short': 114.9660, 'receipt_min_threshold': 11.1698, 'receipt_pct_long': 0.2084, 'receipt_pct_medium': 0.6590, 'receipt_pct_short': 0.2921, 'spending_limit_long': 95.5261, 'spending_limit_medium': 93.9181, 'spending_limit_short': 55.2917}`

**Configuration 5 (Score: -346)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $376.30
- **Parameters**: `{'efficiency_spending_interaction_factor': 0.0653, 'mileage_rate_long': 0.5761, 'mileage_rate_medium': 0.8408, 'mileage_rate_short': 0.6514, 'overspending_per_diem_multiplier': 1.0163, 'per_diem_long': 102.2531, 'per_diem_medium': 138.4641, 'per_diem_short': 99.6850, 'receipt_min_threshold': 10.7667, 'receipt_pct_long': 0.2552, 'receipt_pct_medium': 0.7068, 'receipt_pct_short': 0.5919, 'spending_limit_long': 107.7152, 'spending_limit_medium': 102.3937, 'spending_limit_short': 70.7451}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `102.33`
- **spending_limit_medium**: Sensitivity Score = `48.22`
- **spending_limit_long**: Sensitivity Score = `47.14`
- **per_diem_medium**: Sensitivity Score = `44.92`
- **efficiency_spending_interaction_factor**: Sensitivity Score = `44.12`
- **per_diem_short**: Sensitivity Score = `39.63`
- **per_diem_long**: Sensitivity Score = `36.01`
- **receipt_pct_medium**: Sensitivity Score = `32.20`
- **mileage_rate_long**: Sensitivity Score = `31.69`
- **receipt_pct_long**: Sensitivity Score = `29.51`
- **mileage_rate_medium**: Sensitivity Score = `25.48`
- **receipt_min_threshold**: Sensitivity Score = `20.06`
- **mileage_rate_short**: Sensitivity Score = `17.79`
- **spending_limit_short**: Sensitivity Score = `14.28`
- **receipt_pct_short**: Sensitivity Score = `13.70`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **efficiency_spending_interaction_factor** | `+0.159` | `+nan` | `-0.128` | `-0.177` |
| **mileage_rate_long** | `+0.230` | `+nan` | `+0.070` | `-0.227` |
| **mileage_rate_medium** | `+0.229` | `+nan` | `+0.010` | `-0.233` |
| **mileage_rate_short** | `+0.039` | `+nan` | `-0.117` | `-0.054` |
| **overspending_per_diem_multiplier** | `+0.904` | `+nan` | `+0.197` | `-0.900` |
| **per_diem_long** | `+0.260` | `+nan` | `-0.037` | `-0.270` |
| **per_diem_medium** | `+0.081` | `+nan` | `-0.064` | `-0.090` |
| **per_diem_short** | `+0.071` | `+nan` | `-0.066` | `-0.080` |
| **receipt_min_threshold** | `-0.025` | `+nan` | `+0.100` | `+0.037` |
| **receipt_pct_long** | `-0.110` | `+nan` | `-0.030` | `+0.109` |
| **receipt_pct_medium** | `+0.205` | `+nan` | `+0.164` | `-0.190` |
| **receipt_pct_short** | `+0.123` | `+nan` | `-0.153` | `-0.143` |
| **spending_limit_long** | `-0.169` | `+nan` | `-0.207` | `+0.149` |
| **spending_limit_medium** | `-0.188` | `+nan` | `-0.232` | `+0.165` |
| **spending_limit_short** | `-0.005` | `+nan` | `-0.229` | `-0.022` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### efficiency_spending_interaction_factor
- **Sensitivity (Correlation with Score)**: `+0.159`
- **Top 5 Performing Values**:
  - `value: 0.1450` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 0.1415` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 0.0996` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 0.0548` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 0.0653` (Score: -346, E: 0, C: 3, AE: 376.30)

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.230`
- **Top 5 Performing Values**:
  - `value: 0.6099` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 0.7298` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 0.3330` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 0.6897` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 0.5761` (Score: -346, E: 0, C: 3, AE: 376.30)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.229`
- **Top 5 Performing Values**:
  - `value: 0.7451` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 0.4710` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 0.7900` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 1.0406` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 0.8408` (Score: -346, E: 0, C: 3, AE: 376.30)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.039`
- **Top 5 Performing Values**:
  - `value: 0.6174` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 0.8771` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 0.4947` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 0.5487` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 0.6514` (Score: -346, E: 0, C: 3, AE: 376.30)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.904`
- **Top 5 Performing Values**:
  - `value: 1.1365` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 1.1418` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 1.1898` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 1.0426` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 1.0163` (Score: -346, E: 0, C: 3, AE: 376.30)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.260`
- **Top 5 Performing Values**:
  - `value: 101.1210` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 95.6451` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 104.2959` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 85.0654` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 102.2531` (Score: -346, E: 0, C: 3, AE: 376.30)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.081`
- **Top 5 Performing Values**:
  - `value: 128.9970` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 116.8181` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 136.5218` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 145.9818` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 138.4641` (Score: -346, E: 0, C: 3, AE: 376.30)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.071`
- **Top 5 Performing Values**:
  - `value: 99.9256` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 119.1563` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 114.4461` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 114.9660` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 99.6850` (Score: -346, E: 0, C: 3, AE: 376.30)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.025`
- **Top 5 Performing Values**:
  - `value: 11.7695` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 8.4934` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 8.9037` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 11.1698` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 10.7667` (Score: -346, E: 0, C: 3, AE: 376.30)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.110`
- **Top 5 Performing Values**:
  - `value: 0.1773` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 0.3872` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 0.4244` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 0.2084` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 0.2552` (Score: -346, E: 0, C: 3, AE: 376.30)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.205`
- **Top 5 Performing Values**:
  - `value: 0.8255` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 0.6777` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 0.3992` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 0.6590` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 0.7068` (Score: -346, E: 0, C: 3, AE: 376.30)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.123`
- **Top 5 Performing Values**:
  - `value: 0.3714` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 0.4941` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 0.5868` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 0.2921` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 0.5919` (Score: -346, E: 0, C: 3, AE: 376.30)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `-0.169`
- **Top 5 Performing Values**:
  - `value: 96.3066` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 90.2500` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 120.3270` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 95.5261` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 107.7152` (Score: -346, E: 0, C: 3, AE: 376.30)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.188`
- **Top 5 Performing Values**:
  - `value: 80.8293` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 91.2676` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 105.0928` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 93.9181` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 102.3937` (Score: -346, E: 0, C: 3, AE: 376.30)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.005`
- **Top 5 Performing Values**:
  - `value: 57.8359` (Score: -334, E: 0, C: 0, AE: 334.02)
  - `value: 55.9163` (Score: -338, E: 0, C: 2, AE: 357.85)
  - `value: 69.4512` (Score: -340, E: 0, C: 1, AE: 349.73)
  - `value: 55.2917` (Score: -343, E: 0, C: 4, AE: 383.18)
  - `value: 70.7451` (Score: -346, E: 0, C: 3, AE: 376.30)