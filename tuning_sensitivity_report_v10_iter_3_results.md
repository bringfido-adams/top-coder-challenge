# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: -322)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $341.65
- **Parameters**: `{'mileage_rate_long': 0.6994, 'mileage_rate_medium': 0.6905, 'mileage_rate_short': 0.7704, 'overspending_per_diem_multiplier': 1.1448, 'per_diem_long': 92.7852, 'per_diem_medium': 150.4802, 'per_diem_short': 95.0904, 'receipt_min_threshold': 9.4909, 'receipt_pct_long': 0.3123, 'receipt_pct_medium': 0.8879, 'receipt_pct_short': 0.3931, 'spending_limit_long': 99.3702, 'spending_limit_medium': 112.3336, 'spending_limit_short': 58.8055}`

**Configuration 2 (Score: -323)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $332.58
- **Parameters**: `{'mileage_rate_long': 0.6632, 'mileage_rate_medium': 0.8294, 'mileage_rate_short': 0.9357, 'overspending_per_diem_multiplier': 1.1529, 'per_diem_long': 86.6503, 'per_diem_medium': 143.2834, 'per_diem_short': 106.4758, 'receipt_min_threshold': 8.0880, 'receipt_pct_long': 0.3739, 'receipt_pct_medium': 0.4167, 'receipt_pct_short': 0.5159, 'spending_limit_long': 108.8924, 'spending_limit_medium': 97.9474, 'spending_limit_short': 68.5269}`

**Configuration 3 (Score: -325)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $354.83
- **Parameters**: `{'mileage_rate_long': 0.6823, 'mileage_rate_medium': 0.8151, 'mileage_rate_short': 0.4509, 'overspending_per_diem_multiplier': 1.1417, 'per_diem_long': 83.5018, 'per_diem_medium': 157.1391, 'per_diem_short': 115.4426, 'receipt_min_threshold': 10.7715, 'receipt_pct_long': 0.3014, 'receipt_pct_medium': 0.3019, 'receipt_pct_short': 0.2836, 'spending_limit_long': 108.2879, 'spending_limit_medium': 82.8929, 'spending_limit_short': 54.2905}`

**Configuration 4 (Score: -338)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $348.37
- **Parameters**: `{'mileage_rate_long': 0.5885, 'mileage_rate_medium': 0.7260, 'mileage_rate_short': 0.8772, 'overspending_per_diem_multiplier': 1.1546, 'per_diem_long': 77.4438, 'per_diem_medium': 159.4529, 'per_diem_short': 96.6297, 'receipt_min_threshold': 8.4029, 'receipt_pct_long': 0.4359, 'receipt_pct_medium': 0.3689, 'receipt_pct_short': 0.5747, 'spending_limit_long': 125.3833, 'spending_limit_medium': 114.2848, 'spending_limit_short': 67.7296}`

**Configuration 5 (Score: -338)**
- **Performance**: Exact Matches: 0, Close Matches: 7, Avg Error: $408.50
- **Parameters**: `{'mileage_rate_long': 0.4373, 'mileage_rate_medium': 0.5273, 'mileage_rate_short': 0.5842, 'overspending_per_diem_multiplier': 1.1458, 'per_diem_long': 80.3416, 'per_diem_medium': 135.8853, 'per_diem_short': 92.0720, 'receipt_min_threshold': 8.8751, 'receipt_pct_long': 0.2490, 'receipt_pct_medium': 0.5931, 'receipt_pct_short': 0.4059, 'spending_limit_long': 112.4310, 'spending_limit_medium': 107.4070, 'spending_limit_short': 56.8982}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `108.95`
- **receipt_pct_medium**: Sensitivity Score = `49.56`
- **per_diem_medium**: Sensitivity Score = `43.04`
- **mileage_rate_short**: Sensitivity Score = `38.62`
- **spending_limit_long**: Sensitivity Score = `37.51`
- **spending_limit_short**: Sensitivity Score = `36.16`
- **per_diem_long**: Sensitivity Score = `27.99`
- **mileage_rate_long**: Sensitivity Score = `27.26`
- **mileage_rate_medium**: Sensitivity Score = `25.97`
- **spending_limit_medium**: Sensitivity Score = `20.88`
- **per_diem_short**: Sensitivity Score = `18.60`
- **receipt_pct_short**: Sensitivity Score = `12.62`
- **receipt_min_threshold**: Sensitivity Score = `8.50`
- **receipt_pct_long**: Sensitivity Score = `5.63`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.181` | `+nan` | `-0.172` | `-0.213` |
| **mileage_rate_medium** | `+0.037` | `+nan` | `-0.043` | `-0.044` |
| **mileage_rate_short** | `+0.247` | `+nan` | `-0.148` | `-0.277` |
| **overspending_per_diem_multiplier** | `+0.950` | `+nan` | `+0.198` | `-0.949` |
| **per_diem_long** | `-0.027` | `+nan` | `-0.246` | `-0.010` |
| **per_diem_medium** | `+0.101` | `+nan` | `-0.036` | `-0.109` |
| **per_diem_short** | `+0.047` | `+nan` | `-0.231` | `-0.083` |
| **receipt_min_threshold** | `+0.037` | `+nan` | `-0.056` | `-0.046` |
| **receipt_pct_long** | `+0.042` | `+nan` | `+0.017` | `-0.040` |
| **receipt_pct_medium** | `-0.348` | `+nan` | `+0.105` | `+0.374` |
| **receipt_pct_short** | `+0.013` | `+nan` | `-0.337` | `-0.064` |
| **spending_limit_long** | `+0.033` | `+nan` | `+0.062` | `-0.025` |
| **spending_limit_medium** | `+0.143` | `+nan` | `+0.081` | `-0.135` |
| **spending_limit_short** | `+0.107` | `+nan` | `-0.308` | `-0.157` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.181`
- **Top 5 Performing Values**:
  - `value: 0.6994` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 0.6632` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 0.6823` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 0.5885` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 0.4373` (Score: -338, E: 0, C: 7, AE: 408.50)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.037`
- **Top 5 Performing Values**:
  - `value: 0.6905` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 0.8294` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 0.8151` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 0.7260` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 0.5273` (Score: -338, E: 0, C: 7, AE: 408.50)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.247`
- **Top 5 Performing Values**:
  - `value: 0.7704` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 0.9357` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 0.4509` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 0.8772` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 0.5842` (Score: -338, E: 0, C: 7, AE: 408.50)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.950`
- **Top 5 Performing Values**:
  - `value: 1.1448` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 1.1529` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 1.1417` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 1.1546` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 1.1458` (Score: -338, E: 0, C: 7, AE: 408.50)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.027`
- **Top 5 Performing Values**:
  - `value: 92.7852` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 86.6503` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 83.5018` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 77.4438` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 80.3416` (Score: -338, E: 0, C: 7, AE: 408.50)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.101`
- **Top 5 Performing Values**:
  - `value: 150.4802` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 143.2834` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 157.1391` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 159.4529` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 135.8853` (Score: -338, E: 0, C: 7, AE: 408.50)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.047`
- **Top 5 Performing Values**:
  - `value: 95.0904` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 106.4758` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 115.4426` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 96.6297` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 92.0720` (Score: -338, E: 0, C: 7, AE: 408.50)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.037`
- **Top 5 Performing Values**:
  - `value: 9.4909` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 8.0880` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 10.7715` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 8.4029` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 8.8751` (Score: -338, E: 0, C: 7, AE: 408.50)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `+0.042`
- **Top 5 Performing Values**:
  - `value: 0.3123` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 0.3739` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 0.3014` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 0.4359` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 0.2490` (Score: -338, E: 0, C: 7, AE: 408.50)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.348`
- **Top 5 Performing Values**:
  - `value: 0.8879` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 0.4167` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 0.3019` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 0.3689` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 0.5931` (Score: -338, E: 0, C: 7, AE: 408.50)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.013`
- **Top 5 Performing Values**:
  - `value: 0.3931` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 0.5159` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 0.2836` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 0.5747` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 0.4059` (Score: -338, E: 0, C: 7, AE: 408.50)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.033`
- **Top 5 Performing Values**:
  - `value: 99.3702` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 108.8924` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 108.2879` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 125.3833` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 112.4310` (Score: -338, E: 0, C: 7, AE: 408.50)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.143`
- **Top 5 Performing Values**:
  - `value: 112.3336` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 97.9474` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 82.8929` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 114.2848` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 107.4070` (Score: -338, E: 0, C: 7, AE: 408.50)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.107`
- **Top 5 Performing Values**:
  - `value: 58.8055` (Score: -322, E: 0, C: 2, AE: 341.65)
  - `value: 68.5269` (Score: -323, E: 0, C: 1, AE: 332.58)
  - `value: 54.2905` (Score: -325, E: 0, C: 3, AE: 354.83)
  - `value: 67.7296` (Score: -338, E: 0, C: 1, AE: 348.37)
  - `value: 56.8982` (Score: -338, E: 0, C: 7, AE: 408.50)