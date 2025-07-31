# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 498)**
- **Performance**: Exact Matches: 1, Close Matches: 7, Avg Error: $572.34
- **Parameters**: `{'mileage_rate_long': 0.3495, 'mileage_rate_medium': 0.7127, 'mileage_rate_short': 0.7348, 'overspending_per_diem_multiplier': 0.6670, 'per_diem_long': 78.1703, 'per_diem_medium': 151.0013, 'per_diem_short': 91.1805, 'receipt_min_threshold': 10.5290, 'receipt_pct_long': 0.4362, 'receipt_pct_medium': 0.3890, 'receipt_pct_short': 0.3547, 'spending_limit_long': 109.3137, 'spending_limit_medium': 116.8042, 'spending_limit_short': 77.8562}`

**Configuration 2 (Score: -341)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $370.80
- **Parameters**: `{'mileage_rate_long': 0.6854, 'mileage_rate_medium': 0.6948, 'mileage_rate_short': 0.9178, 'overspending_per_diem_multiplier': 0.9834, 'per_diem_long': 105.4531, 'per_diem_medium': 148.9533, 'per_diem_short': 113.7042, 'receipt_min_threshold': 10.6006, 'receipt_pct_long': 0.3250, 'receipt_pct_medium': 0.4712, 'receipt_pct_short': 0.5893, 'spending_limit_long': 85.6730, 'spending_limit_medium': 102.7144, 'spending_limit_short': 68.3129}`

**Configuration 3 (Score: -378)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $398.34
- **Parameters**: `{'mileage_rate_long': 0.5979, 'mileage_rate_medium': 0.8661, 'mileage_rate_short': 0.6832, 'overspending_per_diem_multiplier': 0.9792, 'per_diem_long': 90.9921, 'per_diem_medium': 123.4587, 'per_diem_short': 96.2811, 'receipt_min_threshold': 9.9883, 'receipt_pct_long': 0.3345, 'receipt_pct_medium': 0.8257, 'receipt_pct_short': 0.2778, 'spending_limit_long': 114.5154, 'spending_limit_medium': 91.3345, 'spending_limit_short': 70.9597}`

**Configuration 4 (Score: -379)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $409.03
- **Parameters**: `{'mileage_rate_long': 0.6236, 'mileage_rate_medium': 0.5224, 'mileage_rate_short': 0.5640, 'overspending_per_diem_multiplier': 0.9566, 'per_diem_long': 94.5540, 'per_diem_medium': 145.9575, 'per_diem_short': 119.2836, 'receipt_min_threshold': 10.8068, 'receipt_pct_long': 0.3395, 'receipt_pct_medium': 0.6306, 'receipt_pct_short': 0.2668, 'spending_limit_long': 120.1126, 'spending_limit_medium': 88.6025, 'spending_limit_short': 85.1773}`

**Configuration 5 (Score: -406)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $425.71
- **Parameters**: `{'mileage_rate_long': 0.5551, 'mileage_rate_medium': 0.9254, 'mileage_rate_short': 0.8730, 'overspending_per_diem_multiplier': 1.0420, 'per_diem_long': 73.5639, 'per_diem_medium': 155.7562, 'per_diem_short': 83.4183, 'receipt_min_threshold': 10.0798, 'receipt_pct_long': 0.2197, 'receipt_pct_medium': 0.7137, 'receipt_pct_short': 0.3247, 'spending_limit_long': 96.8915, 'spending_limit_medium': 102.5201, 'spending_limit_short': 89.1660}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_per_diem_multiplier**: Sensitivity Score = `102.09`
- **spending_limit_long**: Sensitivity Score = `82.78`
- **per_diem_medium**: Sensitivity Score = `75.56`
- **mileage_rate_medium**: Sensitivity Score = `68.93`
- **spending_limit_medium**: Sensitivity Score = `49.38`
- **per_diem_long**: Sensitivity Score = `48.83`
- **receipt_pct_short**: Sensitivity Score = `47.59`
- **mileage_rate_long**: Sensitivity Score = `41.89`
- **receipt_min_threshold**: Sensitivity Score = `40.49`
- **per_diem_short**: Sensitivity Score = `34.55`
- **mileage_rate_short**: Sensitivity Score = `32.82`
- **receipt_pct_medium**: Sensitivity Score = `27.09`
- **receipt_pct_long**: Sensitivity Score = `24.91`
- **spending_limit_short**: Sensitivity Score = `23.74`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **mileage_rate_long** | `-0.072` | `-0.142` | `-0.095` | `-0.091` |
| **mileage_rate_medium** | `+0.230` | `+0.055` | `+0.139` | `-0.329` |
| **mileage_rate_short** | `+0.118` | `+0.093` | `+0.000` | `-0.081` |
| **overspending_per_diem_multiplier** | `+0.499` | `-0.019` | `+0.217` | `-0.932` |
| **per_diem_long** | `-0.148` | `-0.153` | `-0.219` | `+0.017` |
| **per_diem_medium** | `+0.138` | `+0.144` | `+0.226` | `-0.012` |
| **per_diem_short** | `-0.136` | `-0.121` | `-0.055` | `+0.065` |
| **receipt_min_threshold** | `+0.040` | `+0.059` | `+0.212` | `+0.042` |
| **receipt_pct_long** | `+0.051` | `+0.187` | `-0.067` | `+0.175` |
| **receipt_pct_medium** | `-0.090` | `-0.136` | `-0.066` | `-0.044` |
| **receipt_pct_short** | `-0.133` | `-0.074` | `-0.023` | `+0.134` |
| **spending_limit_long** | `+0.238` | `+0.043` | `+0.044` | `-0.375` |
| **spending_limit_medium** | `+0.278` | `+0.252` | `+0.392` | `-0.089` |
| **spending_limit_short** | `-0.037` | `+0.058` | `-0.012` | `+0.154` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `-0.072`
- **Top 5 Performing Values**:
  - `value: 0.3495` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 0.6854` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 0.5979` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 0.6236` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 0.5551` (Score: -406, E: 0, C: 2, AE: 425.71)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.230`
- **Top 5 Performing Values**:
  - `value: 0.7127` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 0.6948` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 0.8661` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 0.5224` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 0.9254` (Score: -406, E: 0, C: 2, AE: 425.71)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.118`
- **Top 5 Performing Values**:
  - `value: 0.7348` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 0.9178` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 0.6832` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 0.5640` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 0.8730` (Score: -406, E: 0, C: 2, AE: 425.71)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.499`
- **Top 5 Performing Values**:
  - `value: 0.6670` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 0.9834` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 0.9792` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 0.9566` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 1.0420` (Score: -406, E: 0, C: 2, AE: 425.71)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.148`
- **Top 5 Performing Values**:
  - `value: 78.1703` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 105.4531` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 90.9921` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 94.5540` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 73.5639` (Score: -406, E: 0, C: 2, AE: 425.71)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.138`
- **Top 5 Performing Values**:
  - `value: 151.0013` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 148.9533` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 123.4587` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 145.9575` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 155.7562` (Score: -406, E: 0, C: 2, AE: 425.71)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `-0.136`
- **Top 5 Performing Values**:
  - `value: 91.1805` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 113.7042` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 96.2811` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 119.2836` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 83.4183` (Score: -406, E: 0, C: 2, AE: 425.71)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.040`
- **Top 5 Performing Values**:
  - `value: 10.5290` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 10.6006` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 9.9883` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 10.8068` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 10.0798` (Score: -406, E: 0, C: 2, AE: 425.71)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `+0.051`
- **Top 5 Performing Values**:
  - `value: 0.4362` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 0.3250` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 0.3345` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 0.3395` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 0.2197` (Score: -406, E: 0, C: 2, AE: 425.71)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `-0.090`
- **Top 5 Performing Values**:
  - `value: 0.3890` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 0.4712` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 0.8257` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 0.6306` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 0.7137` (Score: -406, E: 0, C: 2, AE: 425.71)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.133`
- **Top 5 Performing Values**:
  - `value: 0.3547` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 0.5893` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 0.2778` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 0.2668` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 0.3247` (Score: -406, E: 0, C: 2, AE: 425.71)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.238`
- **Top 5 Performing Values**:
  - `value: 109.3137` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 85.6730` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 114.5154` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 120.1126` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 96.8915` (Score: -406, E: 0, C: 2, AE: 425.71)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.278`
- **Top 5 Performing Values**:
  - `value: 116.8042` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 102.7144` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 91.3345` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 88.6025` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 102.5201` (Score: -406, E: 0, C: 2, AE: 425.71)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.037`
- **Top 5 Performing Values**:
  - `value: 77.8562` (Score: 498, E: 1, C: 7, AE: 572.34)
  - `value: 68.3129` (Score: -341, E: 0, C: 3, AE: 370.80)
  - `value: 70.9597` (Score: -378, E: 0, C: 2, AE: 398.34)
  - `value: 85.1773` (Score: -379, E: 0, C: 3, AE: 409.03)
  - `value: 89.1660` (Score: -406, E: 0, C: 2, AE: 425.71)