# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 351)**
- **Performance**: Exact Matches: 1, Close Matches: 3, Avg Error: $679.49
- **Parameters**: `{'mileage_rate_long': 0.2855, 'mileage_rate_medium': 0.4346, 'mileage_rate_short': 0.6292, 'overspending_per_diem_multiplier': 0.5365, 'per_diem_long': 87.4443, 'per_diem_medium': 126.4909, 'per_diem_short': 83.0375, 'receipt_min_threshold': 9.5390, 'receipt_pct_long': 0.1625, 'receipt_pct_medium': 0.7167, 'receipt_pct_short': 0.7427, 'spending_limit_long': 100.9073, 'spending_limit_medium': 108.7648, 'spending_limit_short': 72.8426}`

**Configuration 2 (Score: -477)**
- **Performance**: Exact Matches: 0, Close Matches: 7, Avg Error: $546.60
- **Parameters**: `{'mileage_rate_long': 0.6598, 'mileage_rate_medium': 0.7491, 'mileage_rate_short': 0.5143, 'overspending_per_diem_multiplier': 0.7204, 'per_diem_long': 77.2044, 'per_diem_medium': 153.9129, 'per_diem_short': 90.1128, 'receipt_min_threshold': 8.7410, 'receipt_pct_long': 0.4452, 'receipt_pct_medium': 0.8520, 'receipt_pct_short': 0.6393, 'spending_limit_long': 92.3199, 'spending_limit_medium': 107.7002, 'spending_limit_short': 62.2313}`

**Configuration 3 (Score: -480)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $480.34
- **Parameters**: `{'mileage_rate_long': 0.7333, 'mileage_rate_medium': 0.9710, 'mileage_rate_short': 0.9183, 'overspending_per_diem_multiplier': 0.6916, 'per_diem_long': 99.9495, 'per_diem_medium': 142.3955, 'per_diem_short': 103.3206, 'receipt_min_threshold': 10.6625, 'receipt_pct_long': 0.3746, 'receipt_pct_medium': 0.8141, 'receipt_pct_short': 0.2718, 'spending_limit_long': 102.4171, 'spending_limit_medium': 83.5966, 'spending_limit_short': 67.0084}`

**Configuration 4 (Score: -495)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $535.46
- **Parameters**: `{'mileage_rate_long': 0.6687, 'mileage_rate_medium': 0.4292, 'mileage_rate_short': 0.5653, 'overspending_per_diem_multiplier': 0.7071, 'per_diem_long': 88.7392, 'per_diem_medium': 130.0858, 'per_diem_short': 112.0748, 'receipt_min_threshold': 8.6682, 'receipt_pct_long': 0.4541, 'receipt_pct_medium': 0.5363, 'receipt_pct_short': 0.3321, 'spending_limit_long': 118.3986, 'spending_limit_medium': 115.0904, 'spending_limit_short': 83.8775}`

**Configuration 5 (Score: -502)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $512.14
- **Parameters**: `{'mileage_rate_long': 0.7391, 'mileage_rate_medium': 0.5417, 'mileage_rate_short': 0.7099, 'overspending_per_diem_multiplier': 0.7317, 'per_diem_long': 88.1484, 'per_diem_medium': 153.9971, 'per_diem_short': 85.3591, 'receipt_min_threshold': 9.8251, 'receipt_pct_long': 0.3893, 'receipt_pct_medium': 0.8240, 'receipt_pct_short': 0.3074, 'spending_limit_long': 91.5898, 'spending_limit_medium': 84.7800, 'spending_limit_short': 80.2084}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `99.95`
- **mileage_rate_short**: Sensitivity Score = `60.38`
- **spending_limit_medium**: Sensitivity Score = `60.24`
- **per_diem_long**: Sensitivity Score = `57.36`
- **receipt_pct_short**: Sensitivity Score = `47.45`
- **receipt_pct_medium**: Sensitivity Score = `44.72`
- **per_diem_short**: Sensitivity Score = `43.67`
- **mileage_rate_medium**: Sensitivity Score = `36.03`
- **spending_limit_short**: Sensitivity Score = `35.94`
- **receipt_pct_long**: Sensitivity Score = `32.32`
- **spending_limit_long**: Sensitivity Score = `25.47`
- **mileage_rate_long**: Sensitivity Score = `25.17`
- **per_diem_medium**: Sensitivity Score = `22.14`
- **receipt_min_threshold**: Sensitivity Score = `20.89`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.057` | `-0.231` | `-0.075` | `-0.549` |
| **mileage_rate_medium** | `-0.154` | `-0.165` | `-0.021` | `+0.013` |
| **mileage_rate_short** | `+0.107` | `+0.016` | `-0.121` | `-0.214` |
| **overspending_per_diem_multiplier** | `+0.494` | `+0.055` | `+0.172` | `-0.876` |
| **per_diem_long** | `-0.119` | `-0.056` | `-0.325` | `+0.081` |
| **per_diem_medium** | `-0.018` | `-0.086` | `-0.003` | `-0.119` |
| **per_diem_short** | `-0.214` | `-0.256` | `-0.236` | `-0.071` |
| **receipt_min_threshold** | `-0.011` | `-0.042` | `-0.102` | `-0.072` |
| **receipt_pct_long** | `-0.200` | `-0.287` | `+0.011` | `-0.107` |
| **receipt_pct_medium** | `+0.037` | `+0.074` | `+0.149` | `+0.086` |
| **receipt_pct_short** | `+0.183` | `+0.235` | `+0.176` | `+0.083` |
| **spending_limit_long** | `-0.017` | `-0.053` | `+0.038` | `-0.055` |
| **spending_limit_medium** | `+0.050` | `+0.114` | `+0.143` | `+0.131` |
| **spending_limit_short** | `-0.096` | `-0.022` | `-0.161` | `+0.126` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.057`
- **Top 5 Performing Values**:
  - `value: 0.2855` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 0.6598` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 0.7333` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 0.6687` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 0.7391` (Score: -502, E: 0, C: 1, AE: 512.14)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `-0.154`
- **Top 5 Performing Values**:
  - `value: 0.4346` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 0.7491` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 0.9710` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 0.4292` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 0.5417` (Score: -502, E: 0, C: 1, AE: 512.14)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.107`
- **Top 5 Performing Values**:
  - `value: 0.6292` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 0.5143` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 0.9183` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 0.5653` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 0.7099` (Score: -502, E: 0, C: 1, AE: 512.14)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.494`
- **Top 5 Performing Values**:
  - `value: 0.5365` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 0.7204` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 0.6916` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 0.7071` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 0.7317` (Score: -502, E: 0, C: 1, AE: 512.14)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.119`
- **Top 5 Performing Values**:
  - `value: 87.4443` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 77.2044` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 99.9495` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 88.7392` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 88.1484` (Score: -502, E: 0, C: 1, AE: 512.14)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.018`
- **Top 5 Performing Values**:
  - `value: 126.4909` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 153.9129` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 142.3955` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 130.0858` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 153.9971` (Score: -502, E: 0, C: 1, AE: 512.14)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.214`
- **Top 5 Performing Values**:
  - `value: 83.0375` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 90.1128` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 103.3206` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 112.0748` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 85.3591` (Score: -502, E: 0, C: 1, AE: 512.14)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.011`
- **Top 5 Performing Values**:
  - `value: 9.5390` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 8.7410` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 10.6625` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 8.6682` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 9.8251` (Score: -502, E: 0, C: 1, AE: 512.14)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.200`
- **Top 5 Performing Values**:
  - `value: 0.1625` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 0.4452` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 0.3746` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 0.4541` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 0.3893` (Score: -502, E: 0, C: 1, AE: 512.14)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.037`
- **Top 5 Performing Values**:
  - `value: 0.7167` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 0.8520` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 0.8141` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 0.5363` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 0.8240` (Score: -502, E: 0, C: 1, AE: 512.14)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.183`
- **Top 5 Performing Values**:
  - `value: 0.7427` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 0.6393` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 0.2718` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 0.3321` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 0.3074` (Score: -502, E: 0, C: 1, AE: 512.14)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `-0.017`
- **Top 5 Performing Values**:
  - `value: 100.9073` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 92.3199` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 102.4171` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 118.3986` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 91.5898` (Score: -502, E: 0, C: 1, AE: 512.14)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.050`
- **Top 5 Performing Values**:
  - `value: 108.7648` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 107.7002` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 83.5966` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 115.0904` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 84.7800` (Score: -502, E: 0, C: 1, AE: 512.14)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.096`
- **Top 5 Performing Values**:
  - `value: 72.8426` (Score: 351, E: 1, C: 3, AE: 679.49)
  - `value: 62.2313` (Score: -477, E: 0, C: 7, AE: 546.60)
  - `value: 67.0084` (Score: -480, E: 0, C: 0, AE: 480.34)
  - `value: 83.8775` (Score: -495, E: 0, C: 4, AE: 535.46)
  - `value: 80.2084` (Score: -502, E: 0, C: 1, AE: 512.14)