# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 656)**
- **Performance**: Exact Matches: 1, Close Matches: 4, Avg Error: $384.16
- **Parameters**: `{'mileage_rate_long': 0.5376, 'mileage_rate_medium': 0.6183, 'mileage_rate_short': 0.5419, 'overspending_penalty_rate': 0.3242, 'overspending_receipt_pct_multiplier': 0.5068, 'per_diem_long': 85.6771, 'per_diem_medium': 147.3224, 'per_diem_short': 93.9352, 'receipt_min_threshold': 8.8995, 'receipt_pct_long': 0.2684, 'receipt_pct_medium': 0.7423, 'receipt_pct_short': 0.5285, 'spending_limit_long': 124.6545, 'spending_limit_medium': 84.2538, 'spending_limit_short': 56.0620}`

**Configuration 2 (Score: -329)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $348.77
- **Parameters**: `{'mileage_rate_long': 0.3954, 'mileage_rate_medium': 1.0352, 'mileage_rate_short': 0.8393, 'overspending_penalty_rate': 0.2554, 'overspending_receipt_pct_multiplier': 0.7086, 'per_diem_long': 88.1529, 'per_diem_medium': 150.5107, 'per_diem_short': 92.1193, 'receipt_min_threshold': 10.2737, 'receipt_pct_long': 0.4396, 'receipt_pct_medium': 0.5741, 'receipt_pct_short': 0.3117, 'spending_limit_long': 86.5564, 'spending_limit_medium': 101.6821, 'spending_limit_short': 50.6158}`

**Configuration 3 (Score: -347)**
- **Performance**: Exact Matches: 0, Close Matches: 6, Avg Error: $407.38
- **Parameters**: `{'mileage_rate_long': 0.3309, 'mileage_rate_medium': 0.5943, 'mileage_rate_short': 0.5771, 'overspending_penalty_rate': 0.4698, 'overspending_receipt_pct_multiplier': 0.6858, 'per_diem_long': 106.3422, 'per_diem_medium': 161.9410, 'per_diem_short': 103.2335, 'receipt_min_threshold': 9.1023, 'receipt_pct_long': 0.4334, 'receipt_pct_medium': 0.8235, 'receipt_pct_short': 0.3559, 'spending_limit_long': 99.6609, 'spending_limit_medium': 115.5749, 'spending_limit_short': 50.2321}`

**Configuration 4 (Score: -361)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $370.65
- **Parameters**: `{'mileage_rate_long': 0.6770, 'mileage_rate_medium': 0.3977, 'mileage_rate_short': 0.8935, 'overspending_penalty_rate': 0.2754, 'overspending_receipt_pct_multiplier': 0.4387, 'per_diem_long': 89.4823, 'per_diem_medium': 118.0915, 'per_diem_short': 106.7908, 'receipt_min_threshold': 8.8019, 'receipt_pct_long': 0.4600, 'receipt_pct_medium': 0.7574, 'receipt_pct_short': 0.4017, 'spending_limit_long': 102.8988, 'spending_limit_medium': 86.9607, 'spending_limit_short': 62.9988}`

**Configuration 5 (Score: -376)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $406.12
- **Parameters**: `{'mileage_rate_long': 0.5262, 'mileage_rate_medium': 0.8347, 'mileage_rate_short': 0.6224, 'overspending_penalty_rate': 0.2886, 'overspending_receipt_pct_multiplier': 0.5892, 'per_diem_long': 92.0530, 'per_diem_medium': 164.6694, 'per_diem_short': 82.3461, 'receipt_min_threshold': 9.0224, 'receipt_pct_long': 0.1702, 'receipt_pct_medium': 0.4843, 'receipt_pct_short': 0.3739, 'spending_limit_long': 119.1557, 'spending_limit_medium': 103.4437, 'spending_limit_short': 53.3114}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_penalty_rate**: Sensitivity Score = `136.93`
- **overspending_receipt_pct_multiplier**: Sensitivity Score = `82.48`
- **mileage_rate_long**: Sensitivity Score = `80.33`
- **receipt_min_threshold**: Sensitivity Score = `80.15`
- **per_diem_short**: Sensitivity Score = `76.98`
- **receipt_pct_medium**: Sensitivity Score = `70.76`
- **spending_limit_long**: Sensitivity Score = `64.93`
- **per_diem_long**: Sensitivity Score = `57.09`
- **spending_limit_short**: Sensitivity Score = `49.48`
- **receipt_pct_long**: Sensitivity Score = `48.20`
- **mileage_rate_medium**: Sensitivity Score = `48.09`
- **per_diem_medium**: Sensitivity Score = `45.81`
- **mileage_rate_short**: Sensitivity Score = `41.90`
- **receipt_pct_short**: Sensitivity Score = `32.29`
- **spending_limit_medium**: Sensitivity Score = `15.00`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `+0.150` | `+0.057` | `+0.152` | `-0.178` |
| **mileage_rate_medium** | `+0.122` | `-0.044` | `+0.207` | `-0.248` |
| **mileage_rate_short** | `-0.107` | `-0.105` | `-0.093` | `+0.047` |
| **overspending_penalty_rate** | `-0.555` | `-0.139` | `-0.080` | `+0.817` |
| **overspending_receipt_pct_multiplier** | `+0.291` | `+0.024` | `+0.319` | `-0.451` |
| **per_diem_long** | `+0.107` | `-0.055` | `-0.106` | `-0.279` |
| **per_diem_medium** | `-0.058` | `+0.047` | `+0.056` | `+0.173` |
| **per_diem_short** | `-0.073` | `-0.088` | `-0.342` | `-0.029` |
| **receipt_min_threshold** | `-0.122` | `-0.137` | `+0.081` | `+0.057` |
| **receipt_pct_long** | `-0.041` | `-0.080` | `+0.017` | `-0.025` |
| **receipt_pct_medium** | `+0.165` | `+0.134` | `+0.159` | `-0.104` |
| **receipt_pct_short** | `+0.053` | `+0.152` | `-0.154` | `+0.076` |
| **spending_limit_long** | `+0.234` | `+0.238` | `+0.140` | `-0.100` |
| **spending_limit_medium** | `+0.039` | `-0.193` | `+0.303` | `-0.275` |
| **spending_limit_short** | `-0.076` | `-0.033` | `-0.042` | `+0.090` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.150`
- **Top 5 Performing Values**:
  - `value: 0.5376` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 0.3954` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 0.3309` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 0.6770` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 0.5262` (Score: -376, E: 0, C: 3, AE: 406.12)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.122`
- **Top 5 Performing Values**:
  - `value: 0.6183` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 1.0352` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 0.5943` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 0.3977` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 0.8347` (Score: -376, E: 0, C: 3, AE: 406.12)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `-0.107`
- **Top 5 Performing Values**:
  - `value: 0.5419` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 0.8393` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 0.5771` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 0.8935` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 0.6224` (Score: -376, E: 0, C: 3, AE: 406.12)

### overspending_penalty_rate
- **Sensitivity (Correlation with Score)**: `-0.555`
- **Top 5 Performing Values**:
  - `value: 0.3242` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 0.2554` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 0.4698` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 0.2754` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 0.2886` (Score: -376, E: 0, C: 3, AE: 406.12)

### overspending_receipt_pct_multiplier
- **Sensitivity (Correlation with Score)**: `+0.291`
- **Top 5 Performing Values**:
  - `value: 0.5068` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 0.7086` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 0.6858` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 0.4387` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 0.5892` (Score: -376, E: 0, C: 3, AE: 406.12)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.107`
- **Top 5 Performing Values**:
  - `value: 85.6771` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 88.1529` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 106.3422` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 89.4823` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 92.0530` (Score: -376, E: 0, C: 3, AE: 406.12)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.058`
- **Top 5 Performing Values**:
  - `value: 147.3224` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 150.5107` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 161.9410` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 118.0915` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 164.6694` (Score: -376, E: 0, C: 3, AE: 406.12)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.073`
- **Top 5 Performing Values**:
  - `value: 93.9352` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 92.1193` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 103.2335` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 106.7908` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 82.3461` (Score: -376, E: 0, C: 3, AE: 406.12)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.122`
- **Top 5 Performing Values**:
  - `value: 8.8995` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 10.2737` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 9.1023` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 8.8019` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 9.0224` (Score: -376, E: 0, C: 3, AE: 406.12)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.041`
- **Top 5 Performing Values**:
  - `value: 0.2684` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 0.4396` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 0.4334` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 0.4600` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 0.1702` (Score: -376, E: 0, C: 3, AE: 406.12)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.165`
- **Top 5 Performing Values**:
  - `value: 0.7423` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 0.5741` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 0.8235` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 0.7574` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 0.4843` (Score: -376, E: 0, C: 3, AE: 406.12)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.053`
- **Top 5 Performing Values**:
  - `value: 0.5285` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 0.3117` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 0.3559` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 0.4017` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 0.3739` (Score: -376, E: 0, C: 3, AE: 406.12)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.234`
- **Top 5 Performing Values**:
  - `value: 124.6545` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 86.5564` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 99.6609` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 102.8988` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 119.1557` (Score: -376, E: 0, C: 3, AE: 406.12)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.039`
- **Top 5 Performing Values**:
  - `value: 84.2538` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 101.6821` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 115.5749` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 86.9607` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 103.4437` (Score: -376, E: 0, C: 3, AE: 406.12)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.076`
- **Top 5 Performing Values**:
  - `value: 56.0620` (Score: 656, E: 1, C: 4, AE: 384.16)
  - `value: 50.6158` (Score: -329, E: 0, C: 2, AE: 348.77)
  - `value: 50.2321` (Score: -347, E: 0, C: 6, AE: 407.38)
  - `value: 62.9988` (Score: -361, E: 0, C: 1, AE: 370.65)
  - `value: 53.3114` (Score: -376, E: 0, C: 3, AE: 406.12)