# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 559)**
- **Performance**: Exact Matches: 1, Close Matches: 3, Avg Error: $471.39
- **Parameters**: `{'mileage_rate_long': 0.4406, 'mileage_rate_medium': 0.8057, 'mileage_rate_short': 0.7422, 'overspending_per_diem_multiplier': 0.8015, 'per_diem_long': 100.6554, 'per_diem_medium': 128.4152, 'per_diem_short': 91.4088, 'receipt_min_threshold': 10.7390, 'receipt_pct_long': 0.1671, 'receipt_pct_medium': 0.7883, 'receipt_pct_short': 0.4546, 'spending_limit_long': 117.5843, 'spending_limit_medium': 116.4593, 'spending_limit_short': 69.8342}`

**Configuration 2 (Score: 393)**
- **Performance**: Exact Matches: 1, Close Matches: 2, Avg Error: $627.09
- **Parameters**: `{'mileage_rate_long': 0.5042, 'mileage_rate_medium': 0.7450, 'mileage_rate_short': 0.5731, 'overspending_per_diem_multiplier': 0.4432, 'per_diem_long': 97.7326, 'per_diem_medium': 148.9002, 'per_diem_short': 98.1876, 'receipt_min_threshold': 9.7229, 'receipt_pct_long': 0.3370, 'receipt_pct_medium': 0.3046, 'receipt_pct_short': 0.2762, 'spending_limit_long': 114.4240, 'spending_limit_medium': 112.0036, 'spending_limit_short': 48.2125}`

**Configuration 3 (Score: 346)**
- **Performance**: Exact Matches: 1, Close Matches: 1, Avg Error: $663.88
- **Parameters**: `{'mileage_rate_long': 0.3760, 'mileage_rate_medium': 0.6318, 'mileage_rate_short': 0.4318, 'overspending_per_diem_multiplier': 0.5416, 'per_diem_long': 91.3674, 'per_diem_medium': 128.5094, 'per_diem_short': 114.9250, 'receipt_min_threshold': 11.3165, 'receipt_pct_long': 0.3375, 'receipt_pct_medium': 0.6199, 'receipt_pct_short': 0.4312, 'spending_limit_long': 88.2922, 'spending_limit_medium': 83.2694, 'spending_limit_short': 65.7091}`

**Configuration 4 (Score: 340)**
- **Performance**: Exact Matches: 1, Close Matches: 2, Avg Error: $680.07
- **Parameters**: `{'mileage_rate_long': 0.4597, 'mileage_rate_medium': 0.5008, 'mileage_rate_short': 0.7098, 'overspending_per_diem_multiplier': 0.4255, 'per_diem_long': 106.3309, 'per_diem_medium': 159.4446, 'per_diem_short': 100.8131, 'receipt_min_threshold': 9.2787, 'receipt_pct_long': 0.3713, 'receipt_pct_medium': 0.8579, 'receipt_pct_short': 0.2607, 'spending_limit_long': 103.1940, 'spending_limit_medium': 111.7257, 'spending_limit_short': 62.9473}`

**Configuration 5 (Score: -359)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $398.66
- **Parameters**: `{'mileage_rate_long': 0.7116, 'mileage_rate_medium': 0.7684, 'mileage_rate_short': 0.5856, 'overspending_per_diem_multiplier': 1.0409, 'per_diem_long': 72.4094, 'per_diem_medium': 142.2894, 'per_diem_short': 101.1615, 'receipt_min_threshold': 11.9716, 'receipt_pct_long': 0.1869, 'receipt_pct_medium': 0.4562, 'receipt_pct_short': 0.5022, 'spending_limit_long': 118.3170, 'spending_limit_medium': 97.1178, 'spending_limit_short': 60.0122}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **mileage_rate_short**: Sensitivity Score = `129.78`
- **mileage_rate_long**: Sensitivity Score = `119.06`
- **spending_limit_medium**: Sensitivity Score = `117.12`
- **per_diem_long**: Sensitivity Score = `106.14`
- **receipt_pct_long**: Sensitivity Score = `92.83`
- **receipt_pct_short**: Sensitivity Score = `80.98`
- **mileage_rate_medium**: Sensitivity Score = `77.51`
- **receipt_min_threshold**: Sensitivity Score = `69.30`
- **per_diem_short**: Sensitivity Score = `68.75`
- **spending_limit_long**: Sensitivity Score = `62.59`
- **spending_limit_short**: Sensitivity Score = `61.39`
- **overspending_per_diem_multiplier**: Sensitivity Score = `34.39`
- **receipt_pct_medium**: Sensitivity Score = `32.45`
- **per_diem_medium**: Sensitivity Score = `32.10`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `-0.068` | `-0.081` | `-0.123` | `-0.063` |
| **mileage_rate_medium** | `+0.178` | `+0.056` | `+0.209` | `-0.313` |
| **mileage_rate_short** | `+0.067` | `+0.030` | `-0.045` | `-0.112` |
| **overspending_per_diem_multiplier** | `+0.005` | `-0.306` | `+0.093` | `-0.905` |
| **per_diem_long** | `+0.321` | `+0.267` | `-0.190` | `-0.158` |
| **per_diem_medium** | `-0.078` | `+0.020` | `-0.040` | `+0.276` |
| **per_diem_short** | `-0.017` | `-0.024` | `-0.274` | `-0.062` |
| **receipt_min_threshold** | `+0.002` | `+0.000` | `-0.008` | `-0.006` |
| **receipt_pct_long** | `-0.105` | `-0.042` | `-0.035` | `+0.173` |
| **receipt_pct_medium** | `-0.002` | `-0.018` | `-0.027` | `-0.052` |
| **receipt_pct_short** | `-0.101` | `-0.110` | `+0.074` | `-0.026` |
| **spending_limit_long** | `+0.024` | `-0.023` | `+0.042` | `-0.131` |
| **spending_limit_medium** | `+0.160` | `+0.142` | `+0.041` | `-0.032` |
| **spending_limit_short** | `+0.163` | `+0.081` | `+0.075` | `-0.218` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `-0.068`
- **Top 5 Performing Values**:
  - `value: 0.4406` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 0.5042` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 0.3760` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 0.4597` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 0.7116` (Score: -359, E: 0, C: 4, AE: 398.66)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.178`
- **Top 5 Performing Values**:
  - `value: 0.8057` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 0.7450` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 0.6318` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 0.5008` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 0.7684` (Score: -359, E: 0, C: 4, AE: 398.66)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.067`
- **Top 5 Performing Values**:
  - `value: 0.7422` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 0.5731` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 0.4318` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 0.7098` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 0.5856` (Score: -359, E: 0, C: 4, AE: 398.66)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.005`
- **Top 5 Performing Values**:
  - `value: 0.8015` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 0.4432` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 0.5416` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 0.4255` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 1.0409` (Score: -359, E: 0, C: 4, AE: 398.66)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.321`
- **Top 5 Performing Values**:
  - `value: 100.6554` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 97.7326` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 91.3674` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 106.3309` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 72.4094` (Score: -359, E: 0, C: 4, AE: 398.66)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.078`
- **Top 5 Performing Values**:
  - `value: 128.4152` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 148.9002` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 128.5094` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 159.4446` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 142.2894` (Score: -359, E: 0, C: 4, AE: 398.66)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.017`
- **Top 5 Performing Values**:
  - `value: 91.4088` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 98.1876` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 114.9250` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 100.8131` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 101.1615` (Score: -359, E: 0, C: 4, AE: 398.66)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.002`
- **Top 5 Performing Values**:
  - `value: 10.7390` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 9.7229` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 11.3165` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 9.2787` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 11.9716` (Score: -359, E: 0, C: 4, AE: 398.66)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.105`
- **Top 5 Performing Values**:
  - `value: 0.1671` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 0.3370` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 0.3375` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 0.3713` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 0.1869` (Score: -359, E: 0, C: 4, AE: 398.66)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.002`
- **Top 5 Performing Values**:
  - `value: 0.7883` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 0.3046` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 0.6199` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 0.8579` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 0.4562` (Score: -359, E: 0, C: 4, AE: 398.66)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.101`
- **Top 5 Performing Values**:
  - `value: 0.4546` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 0.2762` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 0.4312` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 0.2607` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 0.5022` (Score: -359, E: 0, C: 4, AE: 398.66)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.024`
- **Top 5 Performing Values**:
  - `value: 117.5843` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 114.4240` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 88.2922` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 103.1940` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 118.3170` (Score: -359, E: 0, C: 4, AE: 398.66)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.160`
- **Top 5 Performing Values**:
  - `value: 116.4593` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 112.0036` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 83.2694` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 111.7257` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 97.1178` (Score: -359, E: 0, C: 4, AE: 398.66)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.163`
- **Top 5 Performing Values**:
  - `value: 69.8342` (Score: 559, E: 1, C: 3, AE: 471.39)
  - `value: 48.2125` (Score: 393, E: 1, C: 2, AE: 627.09)
  - `value: 65.7091` (Score: 346, E: 1, C: 1, AE: 663.88)
  - `value: 62.9473` (Score: 340, E: 1, C: 2, AE: 680.07)
  - `value: 60.0122` (Score: -359, E: 0, C: 4, AE: 398.66)