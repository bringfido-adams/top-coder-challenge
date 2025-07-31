# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 630)**
- **Performance**: Exact Matches: 1, Close Matches: 4, Avg Error: $410.14
- **Parameters**: `{'efficiency_bonus_long': 99.6887, 'efficiency_bonus_medium': 88.2588, 'efficiency_bonus_short': 111.2023, 'efficiency_spending_interaction_factor': 0.0665, 'mileage_rate_long': 0.3317, 'mileage_rate_medium': 0.9946, 'mileage_rate_short': 0.5864, 'overspending_penalty_rate': 0.4079, 'overspending_receipt_pct_multiplier': 0.6676, 'per_diem_long': 94.2178, 'per_diem_medium': 114.5044, 'per_diem_short': 104.7501, 'receipt_min_threshold': 8.7121, 'receipt_pct_long': 0.3316, 'receipt_pct_medium': 0.3722, 'receipt_pct_short': 0.4951, 'spending_limit_long': 111.6464, 'spending_limit_medium': 110.7221, 'spending_limit_short': 54.0014}`

**Configuration 2 (Score: 373)**
- **Performance**: Exact Matches: 1, Close Matches: 3, Avg Error: $656.97
- **Parameters**: `{'efficiency_bonus_long': 94.8163, 'efficiency_bonus_medium': 104.1515, 'efficiency_bonus_short': 100.4309, 'efficiency_spending_interaction_factor': 0.0901, 'mileage_rate_long': 0.5238, 'mileage_rate_medium': 0.8283, 'mileage_rate_short': 0.6819, 'overspending_penalty_rate': 0.6058, 'overspending_receipt_pct_multiplier': 0.2568, 'per_diem_long': 93.1452, 'per_diem_medium': 131.5497, 'per_diem_short': 90.7006, 'receipt_min_threshold': 11.1940, 'receipt_pct_long': 0.2037, 'receipt_pct_medium': 0.7457, 'receipt_pct_short': 0.4376, 'spending_limit_long': 108.6373, 'spending_limit_medium': 81.5343, 'spending_limit_short': 71.7014}`

**Configuration 3 (Score: -303)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $333.12
- **Parameters**: `{'efficiency_bonus_long': 116.9168, 'efficiency_bonus_medium': 92.6083, 'efficiency_bonus_short': 117.3599, 'efficiency_spending_interaction_factor': 0.0966, 'mileage_rate_long': 0.3944, 'mileage_rate_medium': 0.3708, 'mileage_rate_short': 0.3391, 'overspending_penalty_rate': 0.2589, 'overspending_receipt_pct_multiplier': 0.6646, 'per_diem_long': 99.8410, 'per_diem_medium': 115.5923, 'per_diem_short': 96.8767, 'receipt_min_threshold': 9.9804, 'receipt_pct_long': 0.3245, 'receipt_pct_medium': 0.8292, 'receipt_pct_short': 0.4275, 'spending_limit_long': 95.6312, 'spending_limit_medium': 110.8395, 'spending_limit_short': 57.1622}`

**Configuration 4 (Score: -322)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $332.22
- **Parameters**: `{'efficiency_bonus_long': 107.9040, 'efficiency_bonus_medium': 108.2593, 'efficiency_bonus_short': 92.1143, 'efficiency_spending_interaction_factor': 0.1362, 'mileage_rate_long': 0.6273, 'mileage_rate_medium': 0.5437, 'mileage_rate_short': 0.8754, 'overspending_penalty_rate': 0.2612, 'overspending_receipt_pct_multiplier': 0.7348, 'per_diem_long': 103.4381, 'per_diem_medium': 128.3298, 'per_diem_short': 105.7088, 'receipt_min_threshold': 8.2675, 'receipt_pct_long': 0.4146, 'receipt_pct_medium': 0.7800, 'receipt_pct_short': 0.2683, 'spending_limit_long': 119.2639, 'spending_limit_medium': 118.5522, 'spending_limit_short': 53.6237}`

**Configuration 5 (Score: -372)**
- **Performance**: Exact Matches: 0, Close Matches: 2, Avg Error: $391.73
- **Parameters**: `{'efficiency_bonus_long': 113.4754, 'efficiency_bonus_medium': 110.2080, 'efficiency_bonus_short': 84.3073, 'efficiency_spending_interaction_factor': 0.0782, 'mileage_rate_long': 0.6096, 'mileage_rate_medium': 0.9564, 'mileage_rate_short': 0.4826, 'overspending_penalty_rate': 0.4001, 'overspending_receipt_pct_multiplier': 0.5371, 'per_diem_long': 101.4755, 'per_diem_medium': 123.5547, 'per_diem_short': 115.9784, 'receipt_min_threshold': 10.6206, 'receipt_pct_long': 0.3092, 'receipt_pct_medium': 0.7011, 'receipt_pct_short': 0.5854, 'spending_limit_long': 118.2231, 'spending_limit_medium': 116.4747, 'spending_limit_short': 50.5892}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_penalty_rate**: Sensitivity Score = `145.99`
- **spending_limit_long**: Sensitivity Score = `129.66`
- **mileage_rate_short**: Sensitivity Score = `116.26`
- **per_diem_long**: Sensitivity Score = `92.22`
- **overspending_receipt_pct_multiplier**: Sensitivity Score = `88.09`
- **per_diem_medium**: Sensitivity Score = `85.45`
- **receipt_pct_short**: Sensitivity Score = `78.96`
- **mileage_rate_long**: Sensitivity Score = `72.55`
- **receipt_pct_medium**: Sensitivity Score = `72.44`
- **per_diem_short**: Sensitivity Score = `67.74`
- **efficiency_spending_interaction_factor**: Sensitivity Score = `66.32`
- **receipt_pct_long**: Sensitivity Score = `59.13`
- **spending_limit_medium**: Sensitivity Score = `57.04`
- **efficiency_bonus_short**: Sensitivity Score = `53.66`
- **receipt_min_threshold**: Sensitivity Score = `51.41`
- **efficiency_bonus_medium**: Sensitivity Score = `37.17`
- **mileage_rate_medium**: Sensitivity Score = `35.45`
- **efficiency_bonus_long**: Sensitivity Score = `33.56`
- **spending_limit_short**: Sensitivity Score = `26.99`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **efficiency_bonus_long** | `-0.054` | `-0.051` | `+0.139` | `+0.038` |
| **efficiency_bonus_medium** | `-0.076` | `-0.101` | `+0.232` | `+0.008` |
| **efficiency_bonus_short** | `+0.171` | `+0.071` | `+0.161` | `-0.212` |
| **efficiency_spending_interaction_factor** | `-0.051` | `-0.121` | `+0.145` | `-0.081` |
| **mileage_rate_long** | `-0.173` | `-0.153` | `-0.216` | `+0.074` |
| **mileage_rate_medium** | `+0.080` | `+0.195` | `-0.009` | `+0.158` |
| **mileage_rate_short** | `+0.170` | `+0.033` | `-0.194` | `-0.305` |
| **overspending_penalty_rate** | `-0.452` | `-0.055` | `-0.207` | `+0.795` |
| **overspending_receipt_pct_multiplier** | `+0.279` | `-0.007` | `+0.162` | `-0.554` |
| **per_diem_long** | `+0.160` | `+0.032` | `-0.110` | `-0.280` |
| **per_diem_medium** | `-0.284` | `-0.203` | `-0.307` | `+0.208` |
| **per_diem_short** | `+0.082` | `-0.067` | `+0.121` | `-0.261` |
| **receipt_min_threshold** | `-0.019` | `+0.005` | `-0.209` | `+0.027` |
| **receipt_pct_long** | `+0.012` | `-0.131` | `-0.103` | `-0.249` |
| **receipt_pct_medium** | `+0.052` | `-0.046` | `+0.206` | `-0.159` |
| **receipt_pct_short** | `+0.095` | `+0.105` | `-0.044` | `-0.022` |
| **spending_limit_long** | `+0.283` | `+0.076` | `-0.036` | `-0.446` |
| **spending_limit_medium** | `+0.003` | `-0.069` | `+0.012` | `-0.117` |
| **spending_limit_short** | `-0.023` | `+0.054` | `-0.378` | `+0.098` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### efficiency_bonus_long
- **Sensitivity (Correlation with Score)**: `-0.054`
- **Top 5 Performing Values**:
  - `value: 99.6887` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 94.8163` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 116.9168` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 107.9040` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 113.4754` (Score: -372, E: 0, C: 2, AE: 391.73)

### efficiency_bonus_medium
- **Sensitivity (Correlation with Score)**: `-0.076`
- **Top 5 Performing Values**:
  - `value: 88.2588` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 104.1515` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 92.6083` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 108.2593` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 110.2080` (Score: -372, E: 0, C: 2, AE: 391.73)

### efficiency_bonus_short
- **Sensitivity (Correlation with Score)**: `+0.171`
- **Top 5 Performing Values**:
  - `value: 111.2023` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 100.4309` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 117.3599` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 92.1143` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 84.3073` (Score: -372, E: 0, C: 2, AE: 391.73)

### efficiency_spending_interaction_factor
- **Sensitivity (Correlation with Score)**: `-0.051`
- **Top 5 Performing Values**:
  - `value: 0.0665` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.0901` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.0966` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.1362` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.0782` (Score: -372, E: 0, C: 2, AE: 391.73)

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `-0.173`
- **Top 5 Performing Values**:
  - `value: 0.3317` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.5238` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.3944` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.6273` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.6096` (Score: -372, E: 0, C: 2, AE: 391.73)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.080`
- **Top 5 Performing Values**:
  - `value: 0.9946` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.8283` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.3708` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.5437` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.9564` (Score: -372, E: 0, C: 2, AE: 391.73)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.170`
- **Top 5 Performing Values**:
  - `value: 0.5864` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.6819` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.3391` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.8754` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.4826` (Score: -372, E: 0, C: 2, AE: 391.73)

### overspending_penalty_rate
- **Sensitivity (Correlation with Score)**: `-0.452`
- **Top 5 Performing Values**:
  - `value: 0.4079` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.6058` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.2589` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.2612` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.4001` (Score: -372, E: 0, C: 2, AE: 391.73)

### overspending_receipt_pct_multiplier
- **Sensitivity (Correlation with Score)**: `+0.279`
- **Top 5 Performing Values**:
  - `value: 0.6676` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.2568` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.6646` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.7348` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.5371` (Score: -372, E: 0, C: 2, AE: 391.73)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.160`
- **Top 5 Performing Values**:
  - `value: 94.2178` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 93.1452` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 99.8410` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 103.4381` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 101.4755` (Score: -372, E: 0, C: 2, AE: 391.73)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.284`
- **Top 5 Performing Values**:
  - `value: 114.5044` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 131.5497` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 115.5923` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 128.3298` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 123.5547` (Score: -372, E: 0, C: 2, AE: 391.73)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.082`
- **Top 5 Performing Values**:
  - `value: 104.7501` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 90.7006` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 96.8767` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 105.7088` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 115.9784` (Score: -372, E: 0, C: 2, AE: 391.73)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.019`
- **Top 5 Performing Values**:
  - `value: 8.7121` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 11.1940` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 9.9804` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 8.2675` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 10.6206` (Score: -372, E: 0, C: 2, AE: 391.73)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `+0.012`
- **Top 5 Performing Values**:
  - `value: 0.3316` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.2037` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.3245` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.4146` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.3092` (Score: -372, E: 0, C: 2, AE: 391.73)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.052`
- **Top 5 Performing Values**:
  - `value: 0.3722` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.7457` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.8292` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.7800` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.7011` (Score: -372, E: 0, C: 2, AE: 391.73)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.095`
- **Top 5 Performing Values**:
  - `value: 0.4951` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 0.4376` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 0.4275` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 0.2683` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 0.5854` (Score: -372, E: 0, C: 2, AE: 391.73)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.283`
- **Top 5 Performing Values**:
  - `value: 111.6464` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 108.6373` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 95.6312` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 119.2639` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 118.2231` (Score: -372, E: 0, C: 2, AE: 391.73)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.003`
- **Top 5 Performing Values**:
  - `value: 110.7221` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 81.5343` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 110.8395` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 118.5522` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 116.4747` (Score: -372, E: 0, C: 2, AE: 391.73)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.023`
- **Top 5 Performing Values**:
  - `value: 54.0014` (Score: 630, E: 1, C: 4, AE: 410.14)
  - `value: 71.7014` (Score: 373, E: 1, C: 3, AE: 656.97)
  - `value: 57.1622` (Score: -303, E: 0, C: 3, AE: 333.12)
  - `value: 53.6237` (Score: -322, E: 0, C: 1, AE: 332.22)
  - `value: 50.5892` (Score: -372, E: 0, C: 2, AE: 391.73)