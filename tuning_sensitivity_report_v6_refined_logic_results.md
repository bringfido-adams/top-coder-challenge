# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: -417)**
- **Performance**: Exact Matches: 0, Close Matches: 4, Avg Error: $457.08
- **Parameters**: `{'mileage_rate_long': 0.5690, 'mileage_rate_medium': 0.7535, 'mileage_rate_short': 0.7437, 'overspending_per_diem_multiplier': 0.8817, 'per_diem_long': 83.7292, 'per_diem_medium': 153.0613, 'per_diem_short': 105.5151, 'receipt_min_threshold': 9.5913, 'receipt_pct_long': 0.3929, 'receipt_pct_medium': 0.7402, 'receipt_pct_short': 0.4931, 'spending_limit_long': 96.2323, 'spending_limit_medium': 100.7042, 'spending_limit_short': 71.3696}`

**Configuration 2 (Score: -445)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $465.34
- **Parameters**: `{'mileage_rate_long': 0.6595, 'mileage_rate_medium': 0.7761, 'mileage_rate_short': 0.7284, 'overspending_per_diem_multiplier': 0.8122, 'per_diem_long': 81.8807, 'per_diem_medium': 132.2418, 'per_diem_short': 96.1511, 'receipt_min_threshold': 8.5526, 'receipt_pct_long': 0.3726, 'receipt_pct_medium': 0.7794, 'receipt_pct_short': 0.4103, 'spending_limit_long': 116.3297, 'spending_limit_medium': 104.9346, 'spending_limit_short': 81.2032}`

**Configuration 3 (Score: -447)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $467.03
- **Parameters**: `{'mileage_rate_long': 0.7432, 'mileage_rate_medium': 0.3786, 'mileage_rate_short': 0.4910, 'overspending_per_diem_multiplier': 0.8928, 'per_diem_long': 98.3341, 'per_diem_medium': 160.7684, 'per_diem_short': 106.2398, 'receipt_min_threshold': 10.7094, 'receipt_pct_long': 0.4451, 'receipt_pct_medium': 0.8454, 'receipt_pct_short': 0.2091, 'spending_limit_long': 110.5327, 'spending_limit_medium': 110.4676, 'spending_limit_short': 76.4838}`

**Configuration 4 (Score: -450)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $450.23
- **Parameters**: `{'mileage_rate_long': 0.6505, 'mileage_rate_medium': 0.7529, 'mileage_rate_short': 0.8391, 'overspending_per_diem_multiplier': 0.8170, 'per_diem_long': 103.6610, 'per_diem_medium': 133.0475, 'per_diem_short': 101.5587, 'receipt_min_threshold': 11.5550, 'receipt_pct_long': 0.3543, 'receipt_pct_medium': 0.5569, 'receipt_pct_short': 0.4375, 'spending_limit_long': 92.9454, 'spending_limit_medium': 80.6251, 'spending_limit_short': 89.6095}`

**Configuration 5 (Score: -496)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $496.18
- **Parameters**: `{'mileage_rate_long': 0.7060, 'mileage_rate_medium': 0.8456, 'mileage_rate_short': 0.5892, 'overspending_per_diem_multiplier': 0.6696, 'per_diem_long': 87.4351, 'per_diem_medium': 139.6201, 'per_diem_short': 96.9481, 'receipt_min_threshold': 10.5499, 'receipt_pct_long': 0.2739, 'receipt_pct_medium': 0.6030, 'receipt_pct_short': 0.3686, 'spending_limit_long': 124.4999, 'spending_limit_medium': 116.2093, 'spending_limit_short': 80.8249}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `80.49`
- **spending_limit_long**: Sensitivity Score = `44.58`
- **spending_limit_short**: Sensitivity Score = `38.00`
- **spending_limit_medium**: Sensitivity Score = `31.41`
- **mileage_rate_short**: Sensitivity Score = `30.92`
- **per_diem_long**: Sensitivity Score = `28.08`
- **mileage_rate_long**: Sensitivity Score = `26.48`
- **per_diem_medium**: Sensitivity Score = `23.83`
- **mileage_rate_medium**: Sensitivity Score = `22.70`
- **receipt_pct_long**: Sensitivity Score = `21.94`
- **receipt_pct_medium**: Sensitivity Score = `18.70`
- **per_diem_short**: Sensitivity Score = `12.96`
- **receipt_pct_short**: Sensitivity Score = `6.37`
- **receipt_min_threshold**: Sensitivity Score = `5.49`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.282` | `+nan` | `-0.148` | `-0.316` |
| **mileage_rate_medium** | `+0.163` | `+nan` | `+0.090` | `-0.159` |
| **mileage_rate_short** | `+0.242` | `+nan` | `+0.024` | `-0.250` |
| **overspending_per_diem_multiplier** | `+0.870` | `+nan` | `+0.307` | `-0.870` |
| **per_diem_long** | `-0.120` | `+nan` | `-0.284` | `+0.087` |
| **per_diem_medium** | `+0.104` | `+nan` | `+0.264` | `-0.073` |
| **per_diem_short** | `-0.016` | `+nan` | `+0.017` | `+0.019` |
| **receipt_min_threshold** | `+0.029` | `+nan` | `-0.084` | `-0.042` |
| **receipt_pct_long** | `-0.030` | `+nan` | `-0.023` | `+0.028` |
| **receipt_pct_medium** | `+0.068` | `+nan` | `-0.227` | `-0.103` |
| **receipt_pct_short** | `+0.009` | `+nan` | `-0.086` | `-0.021` |
| **spending_limit_long** | `+0.427` | `+nan` | `+0.193` | `-0.422` |
| **spending_limit_medium** | `+0.096` | `+nan` | `+0.055` | `-0.093` |
| **spending_limit_short** | `+0.124` | `+nan` | `-0.045` | `-0.136` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.282`
- **Top 5 Performing Values**:
  - `value: 0.5690` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 0.6595` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 0.7432` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 0.6505` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 0.7060` (Score: -496, E: 0, C: 0, AE: 496.18)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.163`
- **Top 5 Performing Values**:
  - `value: 0.7535` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 0.7761` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 0.3786` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 0.7529` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 0.8456` (Score: -496, E: 0, C: 0, AE: 496.18)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.242`
- **Top 5 Performing Values**:
  - `value: 0.7437` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 0.7284` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 0.4910` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 0.8391` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 0.5892` (Score: -496, E: 0, C: 0, AE: 496.18)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.870`
- **Top 5 Performing Values**:
  - `value: 0.8817` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 0.8122` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 0.8928` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 0.8170` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 0.6696` (Score: -496, E: 0, C: 0, AE: 496.18)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.120`
- **Top 5 Performing Values**:
  - `value: 83.7292` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 81.8807` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 98.3341` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 103.6610` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 87.4351` (Score: -496, E: 0, C: 0, AE: 496.18)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.104`
- **Top 5 Performing Values**:
  - `value: 153.0613` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 132.2418` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 160.7684` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 133.0475` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 139.6201` (Score: -496, E: 0, C: 0, AE: 496.18)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.016`
- **Top 5 Performing Values**:
  - `value: 105.5151` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 96.1511` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 106.2398` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 101.5587` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 96.9481` (Score: -496, E: 0, C: 0, AE: 496.18)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.029`
- **Top 5 Performing Values**:
  - `value: 9.5913` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 8.5526` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 10.7094` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 11.5550` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 10.5499` (Score: -496, E: 0, C: 0, AE: 496.18)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.030`
- **Top 5 Performing Values**:
  - `value: 0.3929` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 0.3726` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 0.4451` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 0.3543` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 0.2739` (Score: -496, E: 0, C: 0, AE: 496.18)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.068`
- **Top 5 Performing Values**:
  - `value: 0.7402` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 0.7794` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 0.8454` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 0.5569` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 0.6030` (Score: -496, E: 0, C: 0, AE: 496.18)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.009`
- **Top 5 Performing Values**:
  - `value: 0.4931` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 0.4103` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 0.2091` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 0.4375` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 0.3686` (Score: -496, E: 0, C: 0, AE: 496.18)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.427`
- **Top 5 Performing Values**:
  - `value: 96.2323` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 116.3297` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 110.5327` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 92.9454` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 124.4999` (Score: -496, E: 0, C: 0, AE: 496.18)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.096`
- **Top 5 Performing Values**:
  - `value: 100.7042` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 104.9346` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 110.4676` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 80.6251` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 116.2093` (Score: -496, E: 0, C: 0, AE: 496.18)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.124`
- **Top 5 Performing Values**:
  - `value: 71.3696` (Score: -417, E: 0, C: 4, AE: 457.08)
  - `value: 81.2032` (Score: -445, E: 0, C: 2, AE: 465.34)
  - `value: 76.4838` (Score: -447, E: 0, C: 2, AE: 467.03)
  - `value: 89.6095` (Score: -450, E: 0, C: 0, AE: 450.23)
  - `value: 80.8249` (Score: -496, E: 0, C: 0, AE: 496.18)