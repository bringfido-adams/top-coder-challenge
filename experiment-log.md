

    ## Automated Experiment Run: Thu Jul 31 04:36:05 PM CDT 2025
    **Model:** `v7_final_model`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51235960464477,
  "per_diem_medium": 140,
  "per_diem_long": 90.0220346611023,
  "mileage_rate_short": 0.629240283203125,
  "mileage_rate_medium": 0.6808691406249999,
  "mileage_rate_long": 0.5001146484375001,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.32424049072265637,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7781417846679687,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 04:36:05 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 3 (0.30%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $500.83
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $993.46, Error: $1286.36
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1073.02, Error: $1141.62
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1006.97, Error: $1112.86
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1034.97, Error: $1097.88
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $868.44, Error: $1093.52
    ```


    ## Automated Experiment Run: Thu Jul 31 04:36:45 PM CDT 2025
    **Model:** `v7_final_model`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51234291534423,
  "per_diem_medium": 140,
  "per_diem_long": 90.02473117523193,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.65500888671875,
  "mileage_rate_long": 0.5001134277343751,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.32420997314453137,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7814239501953124,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 04:36:45 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.19
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $995.55, Error: $1284.27
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1075.40, Error: $1139.24
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1009.05, Error: $1110.78
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1037.06, Error: $1095.79
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $870.52, Error: $1091.44
    ```


    ## Automated Experiment Run: Thu Jul 31 04:40:58 PM CDT 2025
    **Model:** `v8_iter_1`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51254080276489,
  "per_diem_medium": 140,
  "per_diem_long": 90.01946331672669,
  "mileage_rate_short": 0.6292146484375,
  "mileage_rate_medium": 0.655029638671875,
  "mileage_rate_long": 0.500115869140625,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.324269482421875,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7814,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 04:40:58 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.20
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $995.51, Error: $1284.31
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1075.35, Error: $1139.29
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1009.01, Error: $1110.82
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1037.01, Error: $1095.84
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $870.48, Error: $1091.48
    ```


    ## Automated Experiment Run: Thu Jul 31 04:42:19 PM CDT 2025
    **Model:** `v9_iter_2`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51548500061035,
  "per_diem_medium": 140,
  "per_diem_long": 90.0283095664978,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.655029296875,
  "mileage_rate_long": 0.5010948730468751,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.32408942871093743,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7814,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 04:42:19 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.05
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $996.54, Error: $1283.28
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1076.41, Error: $1138.23
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1010.07, Error: $1109.76
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1038.13, Error: $1094.72
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $871.26, Error: $1090.70
    ```


    ## Automated Experiment Run: Thu Jul 31 04:43:41 PM CDT 2025
    **Model:** `v10_iter_3`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51562159347534,
  "per_diem_medium": 140,
  "per_diem_long": 90.03793687896729,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5029859863281253,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.34756801757812494,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7957356323242186,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 04:43:41 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $493.04
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1007.53, Error: $1272.29
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1088.73, Error: $1125.91
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1021.11, Error: $1098.72
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1049.28, Error: $1083.57
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $881.78, Error: $1080.18
    ```


    ## Automated Experiment Run: Thu Jul 31 04:45:04 PM CDT 2025
    **Model:** `v11_iter_4`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51574066696168,
  "per_diem_medium": 140,
  "per_diem_long": 90.07987716712951,
  "mileage_rate_short": 0.629213427734375,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.503667724609375,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3389375854492188,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7957,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 04:45:04 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 6 (0.60%)
Average Abs. Error:    $492.51
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1008.43, Error: $1271.39
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1089.67, Error: $1124.97
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1022.02, Error: $1097.81
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1050.23, Error: $1082.62
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $882.51, Error: $1079.45
    ```


    ## Automated Experiment Run: Thu Jul 31 04:47:03 PM CDT 2025
    **Model:** `v12_iter_5`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51588715858459,
  "per_diem_medium": 140,
  "per_diem_long": 91.07162949790954,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5041931640625005,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.35040970458984355,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7957335693359374,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 04:47:03 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 5 (0.50%)
Average Abs. Error:    $492.11
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1014.50, Error: $1265.32
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1096.55, Error: $1118.09
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1028.11, Error: $1091.72
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1056.35, Error: $1076.50
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $888.45, Error: $1073.51
    ```


    ## Automated Experiment Run: Thu Jul 31 04:59:17 PM CDT 2025
    **Model:** `v13_iter_6`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 97.7930642539978,
  "per_diem_medium": 140,
  "per_diem_long": 90.14472005119323,
  "mileage_rate_short": 0.651828173828125,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5145264160156251,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.36163101806640635,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.783905029296875,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "efficiency_spending_interaction_factor": 0.1
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 04:59:17 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $496.46
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1012.35, Error: $1267.47
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1092.81, Error: $1121.83
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1026.26, Error: $1093.57
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $883.69, Error: $1078.27
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1055.08, Error: $1077.77
    ```


    ## Automated Experiment Run: Thu Jul 31 05:01:35 PM CDT 2025
    **Model:** `v14_iter_7`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 97.90544046707153,
  "per_diem_medium": 140,
  "per_diem_long": 95.11280891647338,
  "mileage_rate_short": 0.6456111328125,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5155872070312503,
  "receipt_pct_short": 0.4739120483398438,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.31119156494140654,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7848144531250001,
  "efficiency_bonus_short": 100,
  "efficiency_bonus_medium": 100,
  "efficiency_bonus_long": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "efficiency_spending_interaction_factor": 0.1
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 05:01:35 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 4 (0.40%)
Close Matches (<= $1.00): 10 (1.00%)
Average Abs. Error:    $489.39
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1041.29, Error: $1238.53
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1125.74, Error: $1088.90
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1055.22, Error: $1064.61
Case #527: Input: (d:3, m:133, r:$1728.50)
  Expected: $1373.40, Got: $316.39, Error: $1057.01
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $912.36, Error: $1049.60
    ```
