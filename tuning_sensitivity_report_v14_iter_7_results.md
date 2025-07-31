# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 475)**
- **Performance**: Exact Matches: 1, Close Matches: 3, Avg Error: $555.48
- **Parameters**: `{'efficiency_bonus_long': 100.0590, 'efficiency_bonus_medium': 91.5132, 'efficiency_bonus_short': 100.2932, 'efficiency_spending_interaction_factor': 0.1255, 'mileage_rate_long': 0.6337, 'mileage_rate_medium': 0.8410, 'mileage_rate_short': 0.8940, 'overspending_per_diem_multiplier': 0.5806, 'per_diem_long': 83.5337, 'per_diem_medium': 134.1713, 'per_diem_short': 96.7353, 'receipt_min_threshold': 11.7210, 'receipt_pct_long': 0.3044, 'receipt_pct_medium': 0.6880, 'receipt_pct_short': 0.4671, 'spending_limit_long': 93.3072, 'spending_limit_medium': 93.7053, 'spending_limit_short': 61.0308}`

**Configuration 2 (Score: -321)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $351.09
- **Parameters**: `{'efficiency_bonus_long': 97.3043, 'efficiency_bonus_medium': 99.0927, 'efficiency_bonus_short': 106.3034, 'efficiency_spending_interaction_factor': 0.1404, 'mileage_rate_long': 0.7009, 'mileage_rate_medium': 0.7189, 'mileage_rate_short': 0.8681, 'overspending_per_diem_multiplier': 1.1308, 'per_diem_long': 94.7428, 'per_diem_medium': 127.3616, 'per_diem_short': 98.6012, 'receipt_min_threshold': 9.3387, 'receipt_pct_long': 0.3914, 'receipt_pct_medium': 0.8429, 'receipt_pct_short': 0.2894, 'spending_limit_long': 114.6305, 'spending_limit_medium': 108.6661, 'spending_limit_short': 59.7319}`

**Configuration 3 (Score: -331)**
- **Performance**: Exact Matches: 0, Close Matches: 3, Avg Error: $360.90
- **Parameters**: `{'efficiency_bonus_long': 89.5687, 'efficiency_bonus_medium': 84.9087, 'efficiency_bonus_short': 119.9794, 'efficiency_spending_interaction_factor': 0.1307, 'mileage_rate_long': 0.7279, 'mileage_rate_medium': 0.9305, 'mileage_rate_short': 0.3532, 'overspending_per_diem_multiplier': 1.1451, 'per_diem_long': 95.7992, 'per_diem_medium': 113.1948, 'per_diem_short': 112.6431, 'receipt_min_threshold': 8.7596, 'receipt_pct_long': 0.2397, 'receipt_pct_medium': 0.8309, 'receipt_pct_short': 0.5888, 'spending_limit_long': 96.1460, 'spending_limit_medium': 98.4674, 'spending_limit_short': 60.8568}`

**Configuration 4 (Score: -338)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $348.26
- **Parameters**: `{'efficiency_bonus_long': 82.7884, 'efficiency_bonus_medium': 110.2926, 'efficiency_bonus_short': 95.9819, 'efficiency_spending_interaction_factor': 0.0874, 'mileage_rate_long': 0.5847, 'mileage_rate_medium': 0.5435, 'mileage_rate_short': 0.6164, 'overspending_per_diem_multiplier': 1.1896, 'per_diem_long': 95.3774, 'per_diem_medium': 149.5505, 'per_diem_short': 113.6052, 'receipt_min_threshold': 9.8271, 'receipt_pct_long': 0.4313, 'receipt_pct_medium': 0.7942, 'receipt_pct_short': 0.2441, 'spending_limit_long': 96.3070, 'spending_limit_medium': 114.5097, 'spending_limit_short': 68.9822}`

**Configuration 5 (Score: -353)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $363.06
- **Parameters**: `{'efficiency_bonus_long': 104.0459, 'efficiency_bonus_medium': 113.0926, 'efficiency_bonus_short': 86.1645, 'efficiency_spending_interaction_factor': 0.1023, 'mileage_rate_long': 0.5356, 'mileage_rate_medium': 0.7786, 'mileage_rate_short': 0.6956, 'overspending_per_diem_multiplier': 1.0702, 'per_diem_long': 94.8325, 'per_diem_medium': 157.3952, 'per_diem_short': 114.7181, 'receipt_min_threshold': 9.2533, 'receipt_pct_long': 0.3685, 'receipt_pct_medium': 0.7396, 'receipt_pct_short': 0.5036, 'spending_limit_long': 122.5754, 'spending_limit_medium': 95.3424, 'spending_limit_short': 71.9136}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **mileage_rate_long**: Sensitivity Score = `62.87`
- **overspending_per_diem_multiplier**: Sensitivity Score = `61.51`
- **per_diem_medium**: Sensitivity Score = `59.71`
- **efficiency_bonus_long**: Sensitivity Score = `58.28`
- **mileage_rate_short**: Sensitivity Score = `57.29`
- **per_diem_long**: Sensitivity Score = `56.63`
- **spending_limit_medium**: Sensitivity Score = `56.13`
- **spending_limit_long**: Sensitivity Score = `47.52`
- **spending_limit_short**: Sensitivity Score = `45.95`
- **per_diem_short**: Sensitivity Score = `45.40`
- **receipt_pct_long**: Sensitivity Score = `41.92`
- **receipt_pct_short**: Sensitivity Score = `37.94`
- **mileage_rate_medium**: Sensitivity Score = `36.74`
- **efficiency_bonus_medium**: Sensitivity Score = `35.84`
- **efficiency_spending_interaction_factor**: Sensitivity Score = `30.50`
- **receipt_min_threshold**: Sensitivity Score = `27.30`
- **receipt_pct_medium**: Sensitivity Score = `26.22`
- **efficiency_bonus_short**: Sensitivity Score = `24.62`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **efficiency_bonus_long** | `-0.057` | `-0.013` | `-0.239` | `+0.050` |
| **efficiency_bonus_medium** | `-0.012` | `-0.116` | `-0.089` | `-0.170` |
| **efficiency_bonus_short** | `-0.002` | `+0.013` | `-0.065` | `+0.016` |
| **efficiency_spending_interaction_factor** | `+0.104` | `+0.119` | `-0.087` | `-0.010` |
| **mileage_rate_long** | `+0.241` | `+0.110` | `+0.019` | `-0.250` |
| **mileage_rate_medium** | `+0.118` | `+0.099` | `+0.103` | `-0.040` |
| **mileage_rate_short** | `+0.222` | `+0.196` | `+0.161` | `-0.064` |
| **overspending_per_diem_multiplier** | `+0.372` | `-0.178` | `-0.129` | `-0.944` |
| **per_diem_long** | `+0.079` | `-0.092` | `-0.149` | `-0.300` |
| **per_diem_medium** | `-0.135` | `-0.057` | `-0.056` | `+0.141` |
| **per_diem_short** | `+0.032` | `-0.042` | `-0.166` | `-0.143` |
| **receipt_min_threshold** | `+0.044` | `+0.194` | `-0.043` | `+0.218` |
| **receipt_pct_long** | `-0.048` | `-0.056` | `+0.138` | `+0.014` |
| **receipt_pct_medium** | `+0.069` | `+0.074` | `+0.200` | `+0.019` |
| **receipt_pct_short** | `+0.017` | `+0.057` | `+0.312` | `+0.100` |
| **spending_limit_long** | `-0.183` | `-0.156` | `+0.062` | `+0.086` |
| **spending_limit_medium** | `-0.218` | `-0.075` | `+0.177` | `+0.288` |
| **spending_limit_short** | `-0.055` | `+0.016` | `-0.038` | `+0.117` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### efficiency_bonus_long
- **Sensitivity (Correlation with Score)**: `-0.057`
- **Top 5 Performing Values**:
  - `value: 100.0590` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 97.3043` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 89.5687` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 82.7884` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 104.0459` (Score: -353, E: 0, C: 1, AE: 363.06)

### efficiency_bonus_medium
- **Sensitivity (Correlation with Score)**: `-0.012`
- **Top 5 Performing Values**:
  - `value: 91.5132` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 99.0927` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 84.9087` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 110.2926` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 113.0926` (Score: -353, E: 0, C: 1, AE: 363.06)

### efficiency_bonus_short
- **Sensitivity (Correlation with Score)**: `-0.002`
- **Top 5 Performing Values**:
  - `value: 100.2932` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 106.3034` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 119.9794` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 95.9819` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 86.1645` (Score: -353, E: 0, C: 1, AE: 363.06)

### efficiency_spending_interaction_factor
- **Sensitivity (Correlation with Score)**: `+0.104`
- **Top 5 Performing Values**:
  - `value: 0.1255` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 0.1404` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 0.1307` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 0.0874` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 0.1023` (Score: -353, E: 0, C: 1, AE: 363.06)

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.241`
- **Top 5 Performing Values**:
  - `value: 0.6337` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 0.7009` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 0.7279` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 0.5847` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 0.5356` (Score: -353, E: 0, C: 1, AE: 363.06)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.118`
- **Top 5 Performing Values**:
  - `value: 0.8410` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 0.7189` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 0.9305` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 0.5435` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 0.7786` (Score: -353, E: 0, C: 1, AE: 363.06)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `+0.222`
- **Top 5 Performing Values**:
  - `value: 0.8940` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 0.8681` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 0.3532` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 0.6164` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 0.6956` (Score: -353, E: 0, C: 1, AE: 363.06)

### overspending_per_diem_multiplier
- **Sensitivity (Correlation with Score)**: `+0.372`
- **Top 5 Performing Values**:
  - `value: 0.5806` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 1.1308` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 1.1451` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 1.1896` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 1.0702` (Score: -353, E: 0, C: 1, AE: 363.06)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `+0.079`
- **Top 5 Performing Values**:
  - `value: 83.5337` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 94.7428` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 95.7992` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 95.3774` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 94.8325` (Score: -353, E: 0, C: 1, AE: 363.06)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `-0.135`
- **Top 5 Performing Values**:
  - `value: 134.1713` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 127.3616` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 113.1948` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 149.5505` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 157.3952` (Score: -353, E: 0, C: 1, AE: 363.06)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.032`
- **Top 5 Performing Values**:
  - `value: 96.7353` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 98.6012` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 112.6431` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 113.6052` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 114.7181` (Score: -353, E: 0, C: 1, AE: 363.06)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `+0.044`
- **Top 5 Performing Values**:
  - `value: 11.7210` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 9.3387` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 8.7596` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 9.8271` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 9.2533` (Score: -353, E: 0, C: 1, AE: 363.06)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.048`
- **Top 5 Performing Values**:
  - `value: 0.3044` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 0.3914` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 0.2397` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 0.4313` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 0.3685` (Score: -353, E: 0, C: 1, AE: 363.06)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.069`
- **Top 5 Performing Values**:
  - `value: 0.6880` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 0.8429` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 0.8309` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 0.7942` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 0.7396` (Score: -353, E: 0, C: 1, AE: 363.06)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `+0.017`
- **Top 5 Performing Values**:
  - `value: 0.4671` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 0.2894` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 0.5888` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 0.2441` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 0.5036` (Score: -353, E: 0, C: 1, AE: 363.06)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `-0.183`
- **Top 5 Performing Values**:
  - `value: 93.3072` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 114.6305` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 96.1460` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 96.3070` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 122.5754` (Score: -353, E: 0, C: 1, AE: 363.06)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `-0.218`
- **Top 5 Performing Values**:
  - `value: 93.7053` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 108.6661` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 98.4674` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 114.5097` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 95.3424` (Score: -353, E: 0, C: 1, AE: 363.06)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `-0.055`
- **Top 5 Performing Values**:
  - `value: 61.0308` (Score: 475, E: 1, C: 3, AE: 555.48)
  - `value: 59.7319` (Score: -321, E: 0, C: 3, AE: 351.09)
  - `value: 60.8568` (Score: -331, E: 0, C: 3, AE: 360.90)
  - `value: 68.9822` (Score: -338, E: 0, C: 1, AE: 348.26)
  - `value: 71.9136` (Score: -353, E: 0, C: 1, AE: 363.06)