# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 322)**
- **Performance**: Exact Matches: 1, Close Matches: 6, Avg Error: $738.07
- **Parameters**: `{'mileage_rate_long': 0.3458, 'mileage_rate_medium': 0.9103, 'mileage_rate_short': 0.7042, 'overspending_penalty_rate': 0.4028, 'per_diem_long': 75.2510, 'per_diem_medium': 127.1499, 'per_diem_short': 90.5453, 'receipt_min_threshold': 9.1450, 'receipt_pct_long': 0.4302, 'receipt_pct_medium': 0.6633, 'receipt_pct_short': 0.2472, 'spending_limit_long': 91.3440, 'spending_limit_medium': 104.2127, 'spending_limit_short': 54.6886}`

**Configuration 2 (Score: -557)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $587.17
- **Parameters**: `{'mileage_rate_long': 0.6435, 'mileage_rate_medium': 0.5293, 'mileage_rate_short': 0.5878, 'overspending_penalty_rate': 0.2837, 'per_diem_long': 104.5566, 'per_diem_medium': 139.1931, 'per_diem_short': 96.7939, 'receipt_min_threshold': 11.6810, 'receipt_pct_long': 0.5048, 'receipt_pct_medium': 0.6481, 'receipt_pct_short': 0.3030, 'spending_limit_long': 106.3354, 'spending_limit_medium': 90.7249, 'spending_limit_short': 58.1885}`

**Configuration 3 (Score: -558)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $557.79
- **Parameters**: `{'mileage_rate_long': 0.4836, 'mileage_rate_medium': 0.6975, 'mileage_rate_short': 0.7674, 'overspending_penalty_rate': 0.2974, 'per_diem_long': 95.5065, 'per_diem_medium': 151.6165, 'per_diem_short': 115.2569, 'receipt_min_threshold': 10.3938, 'receipt_pct_long': 0.2968, 'receipt_pct_medium': 0.7896, 'receipt_pct_short': 0.3081, 'spending_limit_long': 111.7372, 'spending_limit_medium': 90.8128, 'spending_limit_short': 61.3415}`

**Configuration 4 (Score: -561)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $580.70
- **Parameters**: `{'mileage_rate_long': 0.3143, 'mileage_rate_medium': 0.8802, 'mileage_rate_short': 0.8574, 'overspending_penalty_rate': 0.3369, 'per_diem_long': 98.2372, 'per_diem_medium': 133.5569, 'per_diem_short': 100.0324, 'receipt_min_threshold': 10.8812, 'receipt_pct_long': 0.2819, 'receipt_pct_medium': 0.5122, 'receipt_pct_short': 0.4363, 'spending_limit_long': 117.7437, 'spending_limit_medium': 116.7283, 'spending_limit_short': 56.9451}`

**Configuration 5 (Score: -586)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $585.73
- **Parameters**: `{'mileage_rate_long': 0.5070, 'mileage_rate_medium': 0.3999, 'mileage_rate_short': 0.7004, 'overspending_penalty_rate': 0.2845, 'per_diem_long': 84.1032, 'per_diem_medium': 137.0793, 'per_diem_short': 102.9300, 'receipt_min_threshold': 9.5285, 'receipt_pct_long': 0.2634, 'receipt_pct_medium': 0.4686, 'receipt_pct_short': 0.5830, 'spending_limit_long': 118.9809, 'spending_limit_medium': 98.5502, 'spending_limit_short': 67.5960}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_penalty_rate**: Sensitivity Score = `118.35`
- **receipt_pct_medium**: Sensitivity Score = `65.24`
- **mileage_rate_long**: Sensitivity Score = `63.83`
- **receipt_min_threshold**: Sensitivity Score = `60.67`
- **per_diem_medium**: Sensitivity Score = `59.79`
- **receipt_pct_short**: Sensitivity Score = `57.51`
- **spending_limit_short**: Sensitivity Score = `48.44`
- **mileage_rate_medium**: Sensitivity Score = `45.86`
- **mileage_rate_short**: Sensitivity Score = `40.19`
- **receipt_pct_long**: Sensitivity Score = `39.68`
- **spending_limit_medium**: Sensitivity Score = `31.77`
- **spending_limit_long**: Sensitivity Score = `28.40`
- **per_diem_long**: Sensitivity Score = `25.63`
- **per_diem_short**: Sensitivity Score = `20.69`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `-0.192` | `-0.164` | `-0.207` | `+0.079` |
| **mileage_rate_medium** | `+0.130` | `+0.160` | `+0.067` | `+0.005` |
| **mileage_rate_short** | `+0.075` | `+0.056` | `-0.208` | `-0.085` |
| **overspending_penalty_rate** | `-0.585` | `-0.105` | `-0.050` | `+0.888` |
| **per_diem_long** | `-0.023` | `-0.203` | `-0.135` | `-0.267` |
| **per_diem_medium** | `-0.004` | `-0.083` | `+0.004` | `-0.111` |
| **per_diem_short** | `-0.009` | `-0.153` | `-0.232` | `-0.236` |
| **receipt_min_threshold** | `-0.019` | `-0.098` | `-0.019` | `-0.108` |
| **receipt_pct_long** | `+0.008` | `+0.126` | `+0.007` | `+0.166` |
| **receipt_pct_medium** | `+0.061` | `+0.072` | `+0.033` | `-0.002` |
| **receipt_pct_short** | `-0.251` | `-0.191` | `-0.122` | `+0.160` |
| **spending_limit_long** | `+0.087` | `-0.152` | `-0.109` | `-0.387` |
| **spending_limit_medium** | `+0.019` | `+0.039` | `+0.038` | `+0.027` |
| **spending_limit_short** | `-0.182` | `-0.125` | `-0.171` | `+0.121` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `-0.192`
- **Top 5 Performing Values**:
  - `value: 0.3458` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 0.6435` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 0.4836` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 0.3143` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 0.5070` (Score: -586, E: 0, C: 0, AE: 585.73)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.130`
- **Top 5 Performing Values**:
  - `value: 0.9103` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 0.5293` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 0.6975` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 0.8802` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 0.3999` (Score: -586, E: 0, C: 0, AE: 585.73)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.075`
- **Top 5 Performing Values**:
  - `value: 0.7042` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 0.5878` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 0.7674` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 0.8574` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 0.7004` (Score: -586, E: 0, C: 0, AE: 585.73)

### overspending_penalty_rate
- **Sensitivity (Correlation with Score)**: `-0.585`
- **Top 5 Performing Values**:
  - `value: 0.4028` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 0.2837` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 0.2974` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 0.3369` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 0.2845` (Score: -586, E: 0, C: 0, AE: 585.73)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.023`
- **Top 5 Performing Values**:
  - `value: 75.2510` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 104.5566` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 95.5065` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 98.2372` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 84.1032` (Score: -586, E: 0, C: 0, AE: 585.73)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.004`
- **Top 5 Performing Values**:
  - `value: 127.1499` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 139.1931` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 151.6165` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 133.5569` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 137.0793` (Score: -586, E: 0, C: 0, AE: 585.73)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.009`
- **Top 5 Performing Values**:
  - `value: 90.5453` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 96.7939` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 115.2569` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 100.0324` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 102.9300` (Score: -586, E: 0, C: 0, AE: 585.73)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.019`
- **Top 5 Performing Values**:
  - `value: 9.1450` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 11.6810` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 10.3938` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 10.8812` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 9.5285` (Score: -586, E: 0, C: 0, AE: 585.73)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `+0.008`
- **Top 5 Performing Values**:
  - `value: 0.4302` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 0.5048` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 0.2968` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 0.2819` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 0.2634` (Score: -586, E: 0, C: 0, AE: 585.73)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.061`
- **Top 5 Performing Values**:
  - `value: 0.6633` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 0.6481` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 0.7896` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 0.5122` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 0.4686` (Score: -586, E: 0, C: 0, AE: 585.73)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.251`
- **Top 5 Performing Values**:
  - `value: 0.2472` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 0.3030` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 0.3081` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 0.4363` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 0.5830` (Score: -586, E: 0, C: 0, AE: 585.73)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.087`
- **Top 5 Performing Values**:
  - `value: 91.3440` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 106.3354` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 111.7372` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 117.7437` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 118.9809` (Score: -586, E: 0, C: 0, AE: 585.73)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.019`
- **Top 5 Performing Values**:
  - `value: 104.2127` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 90.7249` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 90.8128` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 116.7283` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 98.5502` (Score: -586, E: 0, C: 0, AE: 585.73)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.182`
- **Top 5 Performing Values**:
  - `value: 54.6886` (Score: 322, E: 1, C: 6, AE: 738.07)
  - `value: 58.1885` (Score: -557, E: 0, C: 3, AE: 587.17)
  - `value: 61.3415` (Score: -558, E: 0, C: 0, AE: 557.79)
  - `value: 56.9451` (Score: -561, E: 0, C: 2, AE: 580.70)
  - `value: 67.5960` (Score: -586, E: 0, C: 0, AE: 585.73)