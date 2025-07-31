# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 470)**
- **Performance**: Exact Matches: 1, Close Matches: 4, Avg Error: $569.67
- **Parameters**: `{'mileage_rate_long': 0.2562, 'mileage_rate_medium': 0.8748, 'mileage_rate_short': 0.3650, 'overspending_per_diem_multiplier': 0.6324, 'per_diem_long': 99.7864, 'per_diem_medium': 166.3034, 'per_diem_short': 106.1243, 'receipt_min_threshold': 8.8924, 'receipt_pct_long': 0.2291, 'receipt_pct_medium': 0.4293, 'receipt_pct_short': 0.4725, 'spending_limit_long': 124.5831, 'spending_limit_medium': 96.0920, 'spending_limit_short': 64.3907}`

**Configuration 2 (Score: 370)**
- **Performance**: Exact Matches: 1, Close Matches: 2, Avg Error: $649.72
- **Parameters**: `{'mileage_rate_long': 0.5006, 'mileage_rate_medium': 0.7827, 'mileage_rate_short': 0.4549, 'overspending_per_diem_multiplier': 0.4428, 'per_diem_long': 96.2003, 'per_diem_medium': 137.7206, 'per_diem_short': 110.9976, 'receipt_min_threshold': 11.9649, 'receipt_pct_long': 0.2700, 'receipt_pct_medium': 0.6719, 'receipt_pct_short': 0.2878, 'spending_limit_long': 106.3871, 'spending_limit_medium': 108.4356, 'spending_limit_short': 56.5922}`

**Configuration 3 (Score: -353)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $382.81
- **Parameters**: `{'mileage_rate_long': 0.3560, 'mileage_rate_medium': 0.4537, 'mileage_rate_short': 0.7630, 'overspending_per_diem_multiplier': 1.1680, 'per_diem_long': 89.0404, 'per_diem_medium': 140.0684, 'per_diem_short': 95.7478, 'receipt_min_threshold': 10.7514, 'receipt_pct_long': 0.4317, 'receipt_pct_medium': 0.6250, 'receipt_pct_short': 0.4607, 'spending_limit_long': 105.8274, 'spending_limit_medium': 100.8866, 'spending_limit_short': 61.2510}`

**Configuration 4 (Score: -391)**
- **Performance**: Exact Matches: 0, Close Matches: 5, Avg Error: $440.83
- **Parameters**: `{'mileage_rate_long': 0.3577, 'mileage_rate_medium': 0.4356, 'mileage_rate_short': 0.5146, 'overspending_per_diem_multiplier': 1.1186, 'per_diem_long': 84.0109, 'per_diem_medium': 128.2343, 'per_diem_short': 106.7811, 'receipt_min_threshold': 9.1311, 'receipt_pct_long': 0.4180, 'receipt_pct_medium': 0.4520, 'receipt_pct_short': 0.2331, 'spending_limit_long': 84.6747, 'spending_limit_medium': 95.9322, 'spending_limit_short': 64.7591}`

**Configuration 5 (Score: -397)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $436.94
- **Parameters**: `{'mileage_rate_long': 0.4121, 'mileage_rate_medium': 0.9416, 'mileage_rate_short': 0.5259, 'overspending_per_diem_multiplier': 1.0650, 'per_diem_long': 78.5241, 'per_diem_medium': 151.0313, 'per_diem_short': 90.4853, 'receipt_min_threshold': 9.0499, 'receipt_pct_long': 0.2398, 'receipt_pct_medium': 0.6655, 'receipt_pct_short': 0.2830, 'spending_limit_long': 122.1266, 'spending_limit_medium': 92.4869, 'spending_limit_short': 63.1030}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **spending_limit_long**: Sensitivity Score = `73.87`
- **spending_limit_medium**: Sensitivity Score = `69.93`
- **receipt_pct_medium**: Sensitivity Score = `66.25`
- **mileage_rate_short**: Sensitivity Score = `63.55`
- **receipt_pct_short**: Sensitivity Score = `60.74`
- **mileage_rate_long**: Sensitivity Score = `55.92`
- **mileage_rate_medium**: Sensitivity Score = `54.32`
- **receipt_pct_long**: Sensitivity Score = `51.48`
- **per_diem_medium**: Sensitivity Score = `48.78`
- **overspending_per_diem_multiplier**: Sensitivity Score = `47.64`
- **spending_limit_short**: Sensitivity Score = `39.91`
- **per_diem_short**: Sensitivity Score = `39.59`
- **receipt_min_threshold**: Sensitivity Score = `34.52`
- **per_diem_long**: Sensitivity Score = `32.29`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `-0.174` | `-0.161` | `-0.170` | `+0.008` |
| **mileage_rate_medium** | `+0.221` | `+0.191` | `+0.011` | `-0.091` |
| **mileage_rate_short** | `-0.244` | `-0.252` | `-0.223` | `-0.056` |
| **overspending_per_diem_multiplier** | `+0.146` | `-0.200` | `+0.286` | `-0.889` |
| **per_diem_long** | `+0.097` | `+0.186` | `-0.218` | `+0.194` |
| **per_diem_medium** | `+0.147` | `+0.171` | `+0.064` | `+0.073` |
| **per_diem_short** | `+0.090` | `+0.138` | `-0.058` | `+0.115` |
| **receipt_min_threshold** | `+0.090` | `+0.091` | `-0.227` | `-0.050` |
| **receipt_pct_long** | `-0.211` | `-0.168` | `-0.031` | `+0.122` |
| **receipt_pct_medium** | `-0.121` | `-0.080` | `-0.083` | `+0.102` |
| **receipt_pct_short** | `-0.085` | `-0.016` | `-0.092` | `+0.173` |
| **spending_limit_long** | `+0.268` | `+0.154` | `+0.233` | `-0.275` |
| **spending_limit_medium** | `+0.022` | `+0.046` | `-0.034` | `+0.056` |
| **spending_limit_short** | `+0.060` | `+0.061` | `+0.237` | `+0.050` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `-0.174`
- **Top 5 Performing Values**:
  - `value: 0.2562` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 0.5006` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 0.3560` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 0.3577` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 0.4121` (Score: -397, E: 0, C: 4, AE: 436.94)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.221`
- **Top 5 Performing Values**:
  - `value: 0.8748` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 0.7827` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 0.4537` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 0.4356` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 0.9416` (Score: -397, E: 0, C: 4, AE: 436.94)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `-0.244`
- **Top 5 Performing Values**:
  - `value: 0.3650` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 0.4549` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 0.7630` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 0.5146` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 0.5259` (Score: -397, E: 0, C: 4, AE: 436.94)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.146`
- **Top 5 Performing Values**:
  - `value: 0.6324` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 0.4428` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 1.1680` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 1.1186` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 1.0650` (Score: -397, E: 0, C: 4, AE: 436.94)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.097`
- **Top 5 Performing Values**:
  - `value: 99.7864` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 96.2003` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 89.0404` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 84.0109` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 78.5241` (Score: -397, E: 0, C: 4, AE: 436.94)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.147`
- **Top 5 Performing Values**:
  - `value: 166.3034` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 137.7206` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 140.0684` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 128.2343` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 151.0313` (Score: -397, E: 0, C: 4, AE: 436.94)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.090`
- **Top 5 Performing Values**:
  - `value: 106.1243` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 110.9976` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 95.7478` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 106.7811` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 90.4853` (Score: -397, E: 0, C: 4, AE: 436.94)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.090`
- **Top 5 Performing Values**:
  - `value: 8.8924` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 11.9649` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 10.7514` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 9.1311` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 9.0499` (Score: -397, E: 0, C: 4, AE: 436.94)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.211`
- **Top 5 Performing Values**:
  - `value: 0.2291` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 0.2700` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 0.4317` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 0.4180` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 0.2398` (Score: -397, E: 0, C: 4, AE: 436.94)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.121`
- **Top 5 Performing Values**:
  - `value: 0.4293` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 0.6719` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 0.6250` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 0.4520` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 0.6655` (Score: -397, E: 0, C: 4, AE: 436.94)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.085`
- **Top 5 Performing Values**:
  - `value: 0.4725` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 0.2878` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 0.4607` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 0.2331` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 0.2830` (Score: -397, E: 0, C: 4, AE: 436.94)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.268`
- **Top 5 Performing Values**:
  - `value: 124.5831` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 106.3871` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 105.8274` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 84.6747` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 122.1266` (Score: -397, E: 0, C: 4, AE: 436.94)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.022`
- **Top 5 Performing Values**:
  - `value: 96.0920` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 108.4356` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 100.8866` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 95.9322` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 92.4869` (Score: -397, E: 0, C: 4, AE: 436.94)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.060`
- **Top 5 Performing Values**:
  - `value: 64.3907` (Score: 470, E: 1, C: 4, AE: 569.67)
  - `value: 56.5922` (Score: 370, E: 1, C: 2, AE: 649.72)
  - `value: 61.2510` (Score: -353, E: 0, C: 3, AE: 382.81)
  - `value: 64.7591` (Score: -391, E: 0, C: 5, AE: 440.83)
  - `value: 63.1030` (Score: -397, E: 0, C: 4, AE: 436.94)