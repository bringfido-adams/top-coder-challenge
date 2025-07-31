# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: -523)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $532.76
- **Parameters**: `{'mileage_rate_long': 0.5875, 'mileage_rate_medium': 0.7960, 'mileage_rate_short': 0.8667, 'overspending_per_diem_multiplier': 0.7243, 'per_diem_long': 106.3481, 'per_diem_medium': 140.8911, 'per_diem_short': 102.2162, 'receipt_min_threshold': 11.8975, 'receipt_pct_long': 0.6847, 'receipt_pct_medium': 0.7089, 'receipt_pct_short': 0.4938, 'spending_limit_long': 82.2048, 'spending_limit_medium': 108.9638, 'spending_limit_short': 88.2850}`

**Configuration 2 (Score: -532)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $551.81
- **Parameters**: `{'mileage_rate_long': 0.5509, 'mileage_rate_medium': 0.4167, 'mileage_rate_short': 0.5285, 'overspending_per_diem_multiplier': 0.6947, 'per_diem_long': 100.3123, 'per_diem_medium': 125.0619, 'per_diem_short': 109.3122, 'receipt_min_threshold': 10.8318, 'receipt_pct_long': 0.2684, 'receipt_pct_medium': 0.6219, 'receipt_pct_short': 0.8661, 'spending_limit_long': 107.0369, 'spending_limit_medium': 101.1563, 'spending_limit_short': 68.7143}`

**Configuration 3 (Score: -542)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $551.92
- **Parameters**: `{'mileage_rate_long': 0.6862, 'mileage_rate_medium': 0.6670, 'mileage_rate_short': 0.7265, 'overspending_per_diem_multiplier': 0.7129, 'per_diem_long': 84.1816, 'per_diem_medium': 120.3873, 'per_diem_short': 82.1688, 'receipt_min_threshold': 9.2192, 'receipt_pct_long': 0.6104, 'receipt_pct_medium': 0.4864, 'receipt_pct_short': 0.5561, 'spending_limit_long': 90.8916, 'spending_limit_medium': 114.0277, 'spending_limit_short': 68.8083}`

**Configuration 4 (Score: -543)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $573.39
- **Parameters**: `{'mileage_rate_long': 0.4487, 'mileage_rate_medium': 0.6296, 'mileage_rate_short': 0.3008, 'overspending_per_diem_multiplier': 0.7428, 'per_diem_long': 89.0835, 'per_diem_medium': 118.0138, 'per_diem_short': 99.8774, 'receipt_min_threshold': 8.8421, 'receipt_pct_long': 0.2804, 'receipt_pct_medium': 0.8470, 'receipt_pct_short': 0.8782, 'spending_limit_long': 107.1403, 'spending_limit_medium': 105.3717, 'spending_limit_short': 87.1419}`

**Configuration 5 (Score: -550)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $559.90
- **Parameters**: `{'mileage_rate_long': 0.6417, 'mileage_rate_medium': 0.8614, 'mileage_rate_short': 0.8680, 'overspending_per_diem_multiplier': 0.6367, 'per_diem_long': 104.2026, 'per_diem_medium': 126.6842, 'per_diem_short': 114.6617, 'receipt_min_threshold': 8.0620, 'receipt_pct_long': 0.5122, 'receipt_pct_medium': 0.9466, 'receipt_pct_short': 0.3522, 'spending_limit_long': 102.1336, 'spending_limit_medium': 134.1881, 'spending_limit_short': 69.8335}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `79.88`
- **spending_limit_long**: Sensitivity Score = `46.82`
- **receipt_pct_short**: Sensitivity Score = `33.74`
- **receipt_pct_medium**: Sensitivity Score = `31.37`
- **mileage_rate_long**: Sensitivity Score = `30.69`
- **mileage_rate_short**: Sensitivity Score = `29.15`
- **receipt_min_threshold**: Sensitivity Score = `25.38`
- **mileage_rate_medium**: Sensitivity Score = `24.60`
- **receipt_pct_long**: Sensitivity Score = `20.96`
- **spending_limit_medium**: Sensitivity Score = `16.99`
- **per_diem_short**: Sensitivity Score = `16.77`
- **per_diem_long**: Sensitivity Score = `15.92`
- **per_diem_medium**: Sensitivity Score = `4.96`
- **spending_limit_short**: Sensitivity Score = `2.78`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.298` | `+nan` | `-0.055` | `-0.317` |
| **mileage_rate_medium** | `+0.244` | `+nan` | `-0.263` | `-0.297` |
| **mileage_rate_short** | `+0.375` | `+nan` | `+0.164` | `-0.358` |
| **overspending_per_diem_multiplier** | `+0.864` | `+nan` | `+0.067` | `-0.881` |
| **per_diem_long** | `-0.060` | `+nan` | `-0.367` | `-0.001` |
| **per_diem_medium** | `+0.020` | `+nan` | `-0.247` | `-0.064` |
| **per_diem_short** | `+0.024` | `+nan` | `-0.048` | `-0.033` |
| **receipt_min_threshold** | `+0.035` | `+nan` | `+0.025` | `-0.032` |
| **receipt_pct_long** | `+0.174` | `+nan` | `+0.102` | `-0.162` |
| **receipt_pct_medium** | `+0.168` | `+nan` | `-0.041` | `-0.180` |
| **receipt_pct_short** | `+0.183` | `+nan` | `+0.139` | `-0.165` |
| **spending_limit_long** | `+0.457` | `+nan` | `+0.180` | `-0.440` |
| **spending_limit_medium** | `+0.008` | `+nan` | `-0.087` | `-0.023` |
| **spending_limit_short** | `-0.028` | `+nan` | `-0.035` | `+0.023` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.298`
- **Top 5 Performing Values**:
  - `value: 0.5875` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 0.5509` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 0.6862` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 0.4487` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 0.6417` (Score: -550, E: 0, C: 1, AE: 559.90)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.244`
- **Top 5 Performing Values**:
  - `value: 0.7960` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 0.4167` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 0.6670` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 0.6296` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 0.8614` (Score: -550, E: 0, C: 1, AE: 559.90)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.375`
- **Top 5 Performing Values**:
  - `value: 0.8667` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 0.5285` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 0.7265` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 0.3008` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 0.8680` (Score: -550, E: 0, C: 1, AE: 559.90)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.864`
- **Top 5 Performing Values**:
  - `value: 0.7243` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 0.6947` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 0.7129` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 0.7428` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 0.6367` (Score: -550, E: 0, C: 1, AE: 559.90)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.060`
- **Top 5 Performing Values**:
  - `value: 106.3481` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 100.3123` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 84.1816` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 89.0835` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 104.2026` (Score: -550, E: 0, C: 1, AE: 559.90)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.020`
- **Top 5 Performing Values**:
  - `value: 140.8911` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 125.0619` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 120.3873` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 118.0138` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 126.6842` (Score: -550, E: 0, C: 1, AE: 559.90)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.024`
- **Top 5 Performing Values**:
  - `value: 102.2162` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 109.3122` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 82.1688` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 99.8774` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 114.6617` (Score: -550, E: 0, C: 1, AE: 559.90)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.035`
- **Top 5 Performing Values**:
  - `value: 11.8975` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 10.8318` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 9.2192` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 8.8421` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 8.0620` (Score: -550, E: 0, C: 1, AE: 559.90)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `+0.174`
- **Top 5 Performing Values**:
  - `value: 0.6847` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 0.2684` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 0.6104` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 0.2804` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 0.5122` (Score: -550, E: 0, C: 1, AE: 559.90)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.168`
- **Top 5 Performing Values**:
  - `value: 0.7089` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 0.6219` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 0.4864` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 0.8470` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 0.9466` (Score: -550, E: 0, C: 1, AE: 559.90)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.183`
- **Top 5 Performing Values**:
  - `value: 0.4938` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 0.8661` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 0.5561` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 0.8782` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 0.3522` (Score: -550, E: 0, C: 1, AE: 559.90)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.457`
- **Top 5 Performing Values**:
  - `value: 82.2048` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 107.0369` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 90.8916` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 107.1403` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 102.1336` (Score: -550, E: 0, C: 1, AE: 559.90)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.008`
- **Top 5 Performing Values**:
  - `value: 108.9638` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 101.1563` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 114.0277` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 105.3717` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 134.1881` (Score: -550, E: 0, C: 1, AE: 559.90)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.028`
- **Top 5 Performing Values**:
  - `value: 88.2850` (Score: -523, E: 0, C: 1, AE: 532.76)
  - `value: 68.7143` (Score: -532, E: 0, C: 2, AE: 551.81)
  - `value: 68.8083` (Score: -542, E: 0, C: 1, AE: 551.92)
  - `value: 87.1419` (Score: -543, E: 0, C: 3, AE: 573.39)
  - `value: 69.8335` (Score: -550, E: 0, C: 1, AE: 559.90)