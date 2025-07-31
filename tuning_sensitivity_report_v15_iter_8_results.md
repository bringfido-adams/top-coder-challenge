# Hyperparameter Tuning Analysis Report

This report summarizes the results of the hyperparameter tuning process.
It provides a detailed analysis of each parameter's sensitivity and
identifies the best performing values found during the trials.

---
## High-Level Analysis

### Best Configurations Summary

**Configuration 1 (Score: 398)**
- **Performance**: Exact Matches: 1, Close Matches: 1, Avg Error: $611.57
- **Parameters**: `{'efficiency_bonus_long': 119.9635, 'efficiency_bonus_medium': 98.6412, 'efficiency_bonus_short': 117.6060, 'efficiency_spending_interaction_factor': 0.0816, 'mileage_rate_long': 0.4188, 'mileage_rate_medium': 0.5091, 'mileage_rate_short': 0.5834, 'overspending_penalty_rate': 0.2825, 'per_diem_long': 91.9702, 'per_diem_medium': 159.3007, 'per_diem_short': 121.6425, 'receipt_min_threshold': 10.0853, 'receipt_pct_long': 0.2774, 'receipt_pct_medium': 0.7747, 'receipt_pct_short': 0.2187, 'spending_limit_long': 90.5139, 'spending_limit_medium': 107.2344, 'spending_limit_short': 61.7488}`

**Configuration 2 (Score: 296)**
- **Performance**: Exact Matches: 1, Close Matches: 2, Avg Error: $723.91
- **Parameters**: `{'efficiency_bonus_long': 83.7086, 'efficiency_bonus_medium': 109.7866, 'efficiency_bonus_short': 99.7575, 'efficiency_spending_interaction_factor': 0.0537, 'mileage_rate_long': 0.7198, 'mileage_rate_medium': 0.8603, 'mileage_rate_short': 0.4467, 'overspending_penalty_rate': 0.5154, 'per_diem_long': 76.3320, 'per_diem_medium': 157.6500, 'per_diem_short': 108.0948, 'receipt_min_threshold': 11.0479, 'receipt_pct_long': 0.4254, 'receipt_pct_medium': 0.8530, 'receipt_pct_short': 0.3153, 'spending_limit_long': 106.5867, 'spending_limit_medium': 109.1423, 'spending_limit_short': 71.3413}`

**Configuration 3 (Score: -570)**
- **Performance**: Exact Matches: 0, Close Matches: 1, Avg Error: $579.80
- **Parameters**: `{'efficiency_bonus_long': 105.3883, 'efficiency_bonus_medium': 83.0677, 'efficiency_bonus_short': 90.6845, 'efficiency_spending_interaction_factor': 0.1150, 'mileage_rate_long': 0.7469, 'mileage_rate_medium': 0.3977, 'mileage_rate_short': 0.8418, 'overspending_penalty_rate': 0.3088, 'per_diem_long': 79.9101, 'per_diem_medium': 118.8050, 'per_diem_short': 111.4135, 'receipt_min_threshold': 8.7028, 'receipt_pct_long': 0.2108, 'receipt_pct_medium': 0.8245, 'receipt_pct_short': 0.4178, 'spending_limit_long': 120.9855, 'spending_limit_medium': 86.8773, 'spending_limit_short': 71.7619}`

**Configuration 4 (Score: -578)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $577.77
- **Parameters**: `{'efficiency_bonus_long': 112.5521, 'efficiency_bonus_medium': 112.5944, 'efficiency_bonus_short': 108.6660, 'efficiency_spending_interaction_factor': 0.1066, 'mileage_rate_long': 0.4187, 'mileage_rate_medium': 0.9183, 'mileage_rate_short': 0.8094, 'overspending_penalty_rate': 0.3121, 'per_diem_long': 97.4722, 'per_diem_medium': 134.4053, 'per_diem_short': 109.3875, 'receipt_min_threshold': 10.9257, 'receipt_pct_long': 0.3414, 'receipt_pct_medium': 0.7373, 'receipt_pct_short': 0.2555, 'spending_limit_long': 105.6589, 'spending_limit_medium': 111.9690, 'spending_limit_short': 66.3767}`

**Configuration 5 (Score: -590)**
- **Performance**: Exact Matches: 0, Close Matches: 0, Avg Error: $589.80
- **Parameters**: `{'efficiency_bonus_long': 104.2037, 'efficiency_bonus_medium': 95.2821, 'efficiency_bonus_short': 112.4275, 'efficiency_spending_interaction_factor': 0.1267, 'mileage_rate_long': 0.7008, 'mileage_rate_medium': 0.9890, 'mileage_rate_short': 0.6626, 'overspending_penalty_rate': 0.3367, 'per_diem_long': 87.4385, 'per_diem_medium': 142.5603, 'per_diem_short': 117.3422, 'receipt_min_threshold': 10.0916, 'receipt_pct_long': 0.2835, 'receipt_pct_medium': 0.3609, 'receipt_pct_short': 0.2452, 'spending_limit_long': 90.3164, 'spending_limit_medium': 81.0394, 'spending_limit_short': 50.9827}`

### Parameter Sensitivity Analysis

Sensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.
- **overspending_penalty_rate**: Sensitivity Score = `113.68`
- **per_diem_medium**: Sensitivity Score = `86.86`
- **spending_limit_medium**: Sensitivity Score = `86.65`
- **spending_limit_short**: Sensitivity Score = `73.24`
- **receipt_pct_medium**: Sensitivity Score = `68.02`
- **per_diem_short**: Sensitivity Score = `64.77`
- **mileage_rate_medium**: Sensitivity Score = `64.58`
- **efficiency_bonus_long**: Sensitivity Score = `63.41`
- **spending_limit_long**: Sensitivity Score = `62.76`
- **receipt_pct_long**: Sensitivity Score = `60.17`
- **mileage_rate_long**: Sensitivity Score = `56.19`
- **efficiency_bonus_short**: Sensitivity Score = `56.08`
- **efficiency_bonus_medium**: Sensitivity Score = `54.77`
- **efficiency_spending_interaction_factor**: Sensitivity Score = `46.71`
- **receipt_min_threshold**: Sensitivity Score = `41.94`
- **mileage_rate_short**: Sensitivity Score = `40.87`
- **receipt_pct_short**: Sensitivity Score = `38.50`
- **per_diem_long**: Sensitivity Score = `38.33`

### Correlation Matrix
This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics.
| Hyperparameter | `score` | `exact_matches` | `close_matches` | `avg_error` |
|---|---|---|---|---|
| **efficiency_bonus_long** | `+0.069` | `+0.031` | `-0.079` | `-0.112` |
| **efficiency_bonus_medium** | `+0.053` | `+0.059` | `-0.156` | `-0.023` |
| **efficiency_bonus_short** | `+0.172` | `+0.129` | `+0.190` | `-0.123` |
| **efficiency_spending_interaction_factor** | `-0.192` | `-0.248` | `-0.085` | `-0.069` |
| **mileage_rate_long** | `+0.170` | `+0.094` | `-0.342` | `-0.258` |
| **mileage_rate_medium** | `+0.046` | `+0.002` | `+0.133` | `-0.093` |
| **mileage_rate_short** | `-0.096` | `-0.150` | `-0.154` | `-0.104` |
| **overspending_penalty_rate** | `-0.462` | `-0.127` | `+0.134` | `+0.882` |
| **per_diem_long** | `-0.069` | `-0.174` | `-0.249` | `-0.237` |
| **per_diem_medium** | `+0.206` | `+0.219` | `-0.002` | `-0.036` |
| **per_diem_short** | `+0.182` | `+0.191` | `+0.027` | `-0.033` |
| **receipt_min_threshold** | `-0.058` | `+0.075` | `+0.073` | `+0.313` |
| **receipt_pct_long** | `-0.034` | `+0.011` | `+0.088` | `+0.118` |
| **receipt_pct_medium** | `+0.260` | `+0.233` | `+0.002` | `-0.139` |
| **receipt_pct_short** | `-0.150` | `-0.226` | `-0.029` | `-0.120` |
| **spending_limit_long** | `+0.029` | `-0.055` | `-0.034` | `-0.195` |
| **spending_limit_medium** | `+0.045` | `+0.149` | `+0.150` | `+0.228` |
| **spending_limit_short** | `+0.262` | `+0.197` | `-0.129` | `-0.238` |

---
## Detailed Parameter-by-Parameter Analysis

This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered.

### efficiency_bonus_long
- **Sensitivity (Correlation with Score)**: `+0.069`
- **Top 5 Performing Values**:
  - `value: 119.9635` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 83.7086` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 105.3883` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 112.5521` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 104.2037` (Score: -590, E: 0, C: 0, AE: 589.80)

### efficiency_bonus_medium
- **Sensitivity (Correlation with Score)**: `+0.053`
- **Top 5 Performing Values**:
  - `value: 98.6412` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 109.7866` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 83.0677` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 112.5944` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 95.2821` (Score: -590, E: 0, C: 0, AE: 589.80)

### efficiency_bonus_short
- **Sensitivity (Correlation with Score)**: `+0.172`
- **Top 5 Performing Values**:
  - `value: 117.6060` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 99.7575` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 90.6845` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 108.6660` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 112.4275` (Score: -590, E: 0, C: 0, AE: 589.80)

### efficiency_spending_interaction_factor
- **Sensitivity (Correlation with Score)**: `-0.192`
- **Top 5 Performing Values**:
  - `value: 0.0816` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 0.0537` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 0.1150` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 0.1066` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 0.1267` (Score: -590, E: 0, C: 0, AE: 589.80)

### mileage_rate_long
- **Sensitivity (Correlation with Score)**: `+0.170`
- **Top 5 Performing Values**:
  - `value: 0.4188` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 0.7198` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 0.7469` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 0.4187` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 0.7008` (Score: -590, E: 0, C: 0, AE: 589.80)

### mileage_rate_medium
- **Sensitivity (Correlation with Score)**: `+0.046`
- **Top 5 Performing Values**:
  - `value: 0.5091` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 0.8603` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 0.3977` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 0.9183` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 0.9890` (Score: -590, E: 0, C: 0, AE: 589.80)

### mileage_rate_short
- **Sensitivity (Correlation with Score)**: `-0.096`
- **Top 5 Performing Values**:
  - `value: 0.5834` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 0.4467` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 0.8418` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 0.8094` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 0.6626` (Score: -590, E: 0, C: 0, AE: 589.80)

### overspending_penalty_rate
- **Sensitivity (Correlation with Score)**: `-0.462`
- **Top 5 Performing Values**:
  - `value: 0.2825` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 0.5154` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 0.3088` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 0.3121` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 0.3367` (Score: -590, E: 0, C: 0, AE: 589.80)

### per_diem_long
- **Sensitivity (Correlation with Score)**: `-0.069`
- **Top 5 Performing Values**:
  - `value: 91.9702` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 76.3320` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 79.9101` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 97.4722` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 87.4385` (Score: -590, E: 0, C: 0, AE: 589.80)

### per_diem_medium
- **Sensitivity (Correlation with Score)**: `+0.206`
- **Top 5 Performing Values**:
  - `value: 159.3007` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 157.6500` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 118.8050` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 134.4053` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 142.5603` (Score: -590, E: 0, C: 0, AE: 589.80)

### per_diem_short
- **Sensitivity (Correlation with Score)**: `+0.182`
- **Top 5 Performing Values**:
  - `value: 121.6425` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 108.0948` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 111.4135` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 109.3875` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 117.3422` (Score: -590, E: 0, C: 0, AE: 589.80)

### receipt_min_threshold
- **Sensitivity (Correlation with Score)**: `-0.058`
- **Top 5 Performing Values**:
  - `value: 10.0853` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 11.0479` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 8.7028` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 10.9257` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 10.0916` (Score: -590, E: 0, C: 0, AE: 589.80)

### receipt_pct_long
- **Sensitivity (Correlation with Score)**: `-0.034`
- **Top 5 Performing Values**:
  - `value: 0.2774` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 0.4254` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 0.2108` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 0.3414` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 0.2835` (Score: -590, E: 0, C: 0, AE: 589.80)

### receipt_pct_medium
- **Sensitivity (Correlation with Score)**: `+0.260`
- **Top 5 Performing Values**:
  - `value: 0.7747` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 0.8530` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 0.8245` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 0.7373` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 0.3609` (Score: -590, E: 0, C: 0, AE: 589.80)

### receipt_pct_short
- **Sensitivity (Correlation with Score)**: `-0.150`
- **Top 5 Performing Values**:
  - `value: 0.2187` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 0.3153` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 0.4178` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 0.2555` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 0.2452` (Score: -590, E: 0, C: 0, AE: 589.80)

### spending_limit_long
- **Sensitivity (Correlation with Score)**: `+0.029`
- **Top 5 Performing Values**:
  - `value: 90.5139` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 106.5867` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 120.9855` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 105.6589` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 90.3164` (Score: -590, E: 0, C: 0, AE: 589.80)

### spending_limit_medium
- **Sensitivity (Correlation with Score)**: `+0.045`
- **Top 5 Performing Values**:
  - `value: 107.2344` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 109.1423` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 86.8773` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 111.9690` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 81.0394` (Score: -590, E: 0, C: 0, AE: 589.80)

### spending_limit_short
- **Sensitivity (Correlation with Score)**: `+0.262`
- **Top 5 Performing Values**:
  - `value: 61.7488` (Score: 398, E: 1, C: 1, AE: 611.57)
  - `value: 71.3413` (Score: 296, E: 1, C: 2, AE: 723.91)
  - `value: 71.7619` (Score: -570, E: 0, C: 1, AE: 579.80)
  - `value: 66.3767` (Score: -578, E: 0, C: 0, AE: 577.77)
  - `value: 50.9827` (Score: -590, E: 0, C: 0, AE: 589.80)