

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


    ## Automated Experiment Run: Thu Jul 31 05:11:57 PM CDT 2025
    **Model:** `v3_configurable`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 94.71999883651733,
  "per_diem_medium": 140,
  "per_diem_long": 81.00356459617615,
  "mileage_rate_short": 0.58,
  "mileage_rate_medium": 0.6218017578125,
  "mileage_rate_long": 0.498939208984375,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3827301025390626,
  "receipt_min_threshold": 8,
  "spending_limit_short": 75,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.5,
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
    --- Automated Experiment Run: Thu Jul 31 05:11:57 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $631.89
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $785.45, Error: $1494.37
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $835.43, Error: $1379.21
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $798.92, Error: $1320.91
Case #335: Input: (d:9, m:1155, r:$1346.40)
  Expected: $2248.12, Got: $940.79, Error: $1307.33
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $826.86, Error: $1305.99
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:02 PM CDT 2025
    **Model:** `v5_tuned_logic`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51233294067383,
  "per_diem_medium": 140,
  "per_diem_long": 90.01387587127685,
  "mileage_rate_short": 0.629240478515625,
  "mileage_rate_medium": 0.6533805664062501,
  "mileage_rate_long": 0.5001183105468751,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.32433286132812517,
  "receipt_min_threshold": 10,
  "spending_limit_short": 75,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.4959,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:02 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $620.81
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $815.58, Error: $1464.24
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $869.72, Error: $1344.92
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $829.09, Error: $1290.74
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $857.09, Error: $1275.76
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $690.55, Error: $1271.41
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:06 PM CDT 2025
    **Model:** `v6_refined_logic`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51233294067383,
  "per_diem_medium": 140,
  "per_diem_long": 90.01927009162902,
  "mileage_rate_short": 0.629240478515625,
  "mileage_rate_medium": 0.6808691406249999,
  "mileage_rate_long": 0.5001158691406251,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3242718261718754,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:06 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 3 (0.30%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $500.84
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $993.45, Error: $1286.37
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1073.00, Error: $1141.64
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1006.95, Error: $1112.88
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1034.96, Error: $1097.89
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $868.42, Error: $1093.54
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:11 PM CDT 2025
    **Model:** `v7_final_model`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51234291534423,
  "per_diem_medium": 140,
  "per_diem_long": 90.0220346611023,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.65500888671875,
  "mileage_rate_long": 0.5001146484375001,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3242404907226563,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:11 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.19
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $995.53, Error: $1284.29
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1075.38, Error: $1139.26
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1009.04, Error: $1110.79
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1037.04, Error: $1095.81
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $870.50, Error: $1091.46
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:15 PM CDT 2025
    **Model:** `v8_iter_1`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5154840801239,
  "per_diem_medium": 140,
  "per_diem_long": 90.02140642814636,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.655029638671875,
  "mileage_rate_long": 0.5001146484375,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.32424812011718773,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:15 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.20
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $995.51, Error: $1284.31
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1075.36, Error: $1139.28
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1009.02, Error: $1110.81
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1037.02, Error: $1095.83
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $870.49, Error: $1091.47
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:20 PM CDT 2025
    **Model:** `v9_iter_2`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51254172325135,
  "per_diem_medium": 140,
  "per_diem_long": 90.09434912872314,
  "mileage_rate_short": 0.6292146484375,
  "mileage_rate_medium": 0.655029296875,
  "mileage_rate_long": 0.5007567382812497,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.32329749755859427,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:20 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 7 (0.70%)
Average Abs. Error:    $500.99
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $996.56, Error: $1283.26
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1076.47, Error: $1138.17
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1010.08, Error: $1109.75
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1038.12, Error: $1094.73
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $871.37, Error: $1090.59
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:24 PM CDT 2025
    **Model:** `v10_iter_3`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51573007392884,
  "per_diem_medium": 140,
  "per_diem_long": 90.03951640205383,
  "mileage_rate_short": 0.629198779296875,
  "mileage_rate_medium": 0.655029296875,
  "mileage_rate_long": 0.5029859863281253,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.34754970703124993,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:24 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 9 (0.90%)
Average Abs. Error:    $501.82
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $998.50, Error: $1281.32
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1078.42, Error: $1136.22
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1012.08, Error: $1107.75
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1040.25, Error: $1092.60
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $872.76, Error: $1089.20
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:29 PM CDT 2025
    **Model:** `v11_iter_4`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51799968299866,
  "per_diem_medium": 140,
  "per_diem_long": 95.0879202178955,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5040119628906247,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.34582845458984357,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7957167846679687,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:29 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 6 (0.60%)
Average Abs. Error:    $488.85
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1036.68, Error: $1243.14
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1121.92, Error: $1092.72
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1050.29, Error: $1069.54
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1078.51, Error: $1054.34
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $910.67, Error: $1051.29
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:33 PM CDT 2025
    **Model:** `v12_iter_5`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51574053115844,
  "per_diem_medium": 140,
  "per_diem_long": 90.29945728530883,
  "mileage_rate_short": 0.629213427734375,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.530505419921875,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3595756591796876,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:33 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 3 (0.30%)
Close Matches (<= $1.00): 7 (0.70%)
Average Abs. Error:    $489.97
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1036.65, Error: $1243.17
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1118.58, Error: $1096.06
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1050.97, Error: $1068.86
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $904.02, Error: $1057.94
Case #935: Input: (d:7, m:759, r:$1694.02)
  Expected: $1960.92, Got: $905.61, Error: $1055.31
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:38 PM CDT 2025
    **Model:** `v13_iter_6`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 97.88288964576721,
  "per_diem_medium": 139.46649551391602,
  "per_diem_long": 90.44457909812927,
  "mileage_rate_short": 0.64790849609375,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5038257324218751,
  "receipt_pct_short": 0.4171493530273438,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3190239013671875,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7878173828125001,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:38 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 9 (0.90%)
Average Abs. Error:    $494.31
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1005.71, Error: $1274.11
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1086.55, Error: $1128.09
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1019.33, Error: $1100.50
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1047.55, Error: $1085.30
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $879.72, Error: $1082.24
    ```


    ## Automated Experiment Run: Thu Jul 31 05:12:43 PM CDT 2025
    **Model:** `v14_iter_7`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 97.88288964576721,
  "per_diem_medium": 140,
  "per_diem_long": 95.07916328659057,
  "mileage_rate_short": 0.64790849609375,
  "mileage_rate_medium": 0.6981335449218751,
  "mileage_rate_long": 0.5040442382812502,
  "receipt_pct_short": 0.4171493530273438,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3379219116210938,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7878173828125001,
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
    --- Automated Experiment Run: Thu Jul 31 05:12:43 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 9 (0.90%)
Average Abs. Error:    $491.37
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1031.49, Error: $1248.33
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1115.98, Error: $1098.66
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1045.11, Error: $1074.72
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1073.35, Error: $1059.50
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $905.44, Error: $1056.52
    ```


    ## Automated Experiment Run: Thu Jul 31 05:22:36 PM CDT 2025
    **Model:** `v3_configurable`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5049102306366,
  "per_diem_medium": 115.45765995979309,
  "per_diem_long": 80.31009435653687,
  "mileage_rate_short": 0.6189245605468751,
  "mileage_rate_medium": 0.626468505859375,
  "mileage_rate_long": 0.48337280273437494,
  "receipt_pct_short": 0.5277572631835937,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.4452545166015623,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 125,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.6756912231445313,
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
    --- Automated Experiment Run: Thu Jul 31 05:22:36 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 6 (0.60%)
Average Abs. Error:    $568.71
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $866.13, Error: $1413.69
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $929.58, Error: $1285.06
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $879.18, Error: $1240.65
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $906.25, Error: $1226.60
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $745.28, Error: $1216.68
    ```


    ## Automated Experiment Run: Thu Jul 31 05:22:41 PM CDT 2025
    **Model:** `v5_tuned_logic`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5056262260437,
  "per_diem_medium": 135.05196452140808,
  "per_diem_long": 90.02196660575866,
  "mileage_rate_short": 0.612936767578125,
  "mileage_rate_medium": 0.697626953125,
  "mileage_rate_long": 0.5001146484375,
  "receipt_pct_short": 0.5133294311523439,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3242413085937502,
  "receipt_min_threshold": 10,
  "spending_limit_short": 75,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.5085098632812499,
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
    --- Automated Experiment Run: Thu Jul 31 05:22:41 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 3 (0.30%)
Close Matches (<= $1.00): 10 (1.00%)
Average Abs. Error:    $614.34
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $823.55, Error: $1456.27
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $878.83, Error: $1335.81
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $837.06, Error: $1282.77
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $865.06, Error: $1267.79
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $698.53, Error: $1263.43
    ```


    ## Automated Experiment Run: Thu Jul 31 05:22:47 PM CDT 2025
    **Model:** `v6_refined_logic`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51233294067383,
  "per_diem_medium": 140,
  "per_diem_long": 90.01927009162902,
  "mileage_rate_short": 0.629240478515625,
  "mileage_rate_medium": 0.6808691406249999,
  "mileage_rate_long": 0.5001158691406251,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3242718261718754,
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
    --- Automated Experiment Run: Thu Jul 31 05:22:47 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 3 (0.30%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $500.84
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $993.45, Error: $1286.37
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1073.00, Error: $1141.64
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1006.95, Error: $1112.88
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1034.96, Error: $1097.89
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $868.42, Error: $1093.54
    ```


    ## Automated Experiment Run: Thu Jul 31 05:22:51 PM CDT 2025
    **Model:** `v7_final_model`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51234291534423,
  "per_diem_medium": 140,
  "per_diem_long": 90.01984001808167,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.65500888671875,
  "mileage_rate_long": 0.500115869140625,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.32426490478515624,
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
    --- Automated Experiment Run: Thu Jul 31 05:22:51 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.19
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $995.52, Error: $1284.30
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1075.37, Error: $1139.27
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1009.03, Error: $1110.80
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1037.03, Error: $1095.82
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $870.49, Error: $1091.47
    ```


    ## Automated Experiment Run: Thu Jul 31 05:22:56 PM CDT 2025
    **Model:** `v8_iter_1`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51248119812011,
  "per_diem_medium": 140,
  "per_diem_long": 90.01946331672669,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.655010107421875,
  "mileage_rate_long": 0.500115869140625,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.324269482421875,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7814228881835937,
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
    --- Automated Experiment Run: Thu Jul 31 05:22:56 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.19
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $995.52, Error: $1284.30
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1075.36, Error: $1139.28
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1009.02, Error: $1110.81
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1037.03, Error: $1095.82
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $870.49, Error: $1091.47
    ```


    ## Automated Experiment Run: Thu Jul 31 05:23:01 PM CDT 2025
    **Model:** `v9_iter_2`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51268239021302,
  "per_diem_medium": 140,
  "per_diem_long": 90.0298759765625,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.655010986328125,
  "mileage_rate_long": 0.50109365234375,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3240726440429688,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7814213623046875,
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
    --- Automated Experiment Run: Thu Jul 31 05:23:01 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.04
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $996.56, Error: $1283.26
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1076.43, Error: $1138.21
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1010.09, Error: $1109.74
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1038.15, Error: $1094.70
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $871.29, Error: $1090.67
    ```


    ## Automated Experiment Run: Thu Jul 31 05:23:05 PM CDT 2025
    **Model:** `v10_iter_3`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51562159347534,
  "per_diem_medium": 140,
  "per_diem_long": 90.51506609992981,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5023426757812507,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3237261596679686,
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
    --- Automated Experiment Run: Thu Jul 31 05:23:05 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 6 (0.60%)
Average Abs. Error:    $491.55
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1009.54, Error: $1270.28
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1091.11, Error: $1123.53
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1023.10, Error: $1096.73
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1051.23, Error: $1081.62
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $883.95, Error: $1078.01
    ```


    ## Automated Experiment Run: Thu Jul 31 05:23:10 PM CDT 2025
    **Model:** `v11_iter_4`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51574066696168,
  "per_diem_medium": 140,
  "per_diem_long": 90.05701640167236,
  "mileage_rate_short": 0.629213427734375,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5029841308593751,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.34736806640625034,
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
    --- Automated Experiment Run: Thu Jul 31 05:23:10 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $493.03
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1007.61, Error: $1272.21
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1088.83, Error: $1125.81
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1021.19, Error: $1098.64
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1049.36, Error: $1083.49
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $881.86, Error: $1080.10
    ```


    ## Automated Experiment Run: Thu Jul 31 05:23:14 PM CDT 2025
    **Model:** `v12_iter_5`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51799954719543,
  "per_diem_medium": 140,
  "per_diem_long": 90.16712782135009,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5546289550781255,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.33756333007812517,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7957167846679687,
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
    --- Automated Experiment Run: Thu Jul 31 05:23:14 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $485.71
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1060.19, Error: $1219.63
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1142.47, Error: $1072.17
Case #527: Input: (d:3, m:133, r:$1728.50)
  Expected: $1373.40, Got: $328.41, Error: $1044.99
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1075.16, Error: $1044.67
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $921.53, Error: $1040.43
    ```


    ## Automated Experiment Run: Thu Jul 31 05:23:19 PM CDT 2025
    **Model:** `v13_iter_6`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 97.90934457130432,
  "per_diem_medium": 140,
  "per_diem_long": 90.1678418849945,
  "mileage_rate_short": 0.6479182617187501,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5545337402343753,
  "receipt_pct_short": 0.4408889770507813,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3375557006835938,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7842178344726562,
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
    --- Automated Experiment Run: Thu Jul 31 05:23:19 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 3 (0.30%)
Close Matches (<= $1.00): 9 (0.90%)
Average Abs. Error:    $490.09
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1052.92, Error: $1226.90
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1134.19, Error: $1080.45
Case #527: Input: (d:3, m:133, r:$1728.50)
  Expected: $1373.40, Got: $316.53, Error: $1056.87
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1067.91, Error: $1051.92
Case #889: Input: (d:3, m:91, r:$1640.15)
  Expected: $1338.30, Got: $289.31, Error: $1048.99
    ```


    ## Automated Experiment Run: Thu Jul 31 05:23:24 PM CDT 2025
    **Model:** `v14_iter_7`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 101.27208008117675,
  "per_diem_medium": 140,
  "per_diem_long": 90.1588189338684,
  "mileage_rate_short": 0.64790849609375,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.49291630859375,
  "receipt_pct_short": 0.4675079345703125,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.36210404052734346,
  "receipt_min_threshold": 12,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.7957,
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
    --- Automated Experiment Run: Thu Jul 31 05:23:24 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 5 (0.50%)
Average Abs. Error:    $494.17
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $998.13, Error: $1281.69
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1079.25, Error: $1135.39
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1011.46, Error: $1108.37
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1039.07, Error: $1093.78
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $874.87, Error: $1087.09
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:23 PM CDT 2025
    **Model:** `v3_configurable`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.21619956159513,
  "per_diem_medium": 140.89111116573676,
  "per_diem_long": 106.34810640917843,
  "mileage_rate_short": 0.8667276978663239,
  "mileage_rate_medium": 0.795991588965655,
  "mileage_rate_long": 0.5874967131587596,
  "receipt_pct_short": 0.4937890980254742,
  "receipt_pct_medium": 0.7089112071126636,
  "receipt_pct_long": 0.6847416813278243,
  "receipt_min_threshold": 11.897529804767636,
  "spending_limit_short": 88.28496549701524,
  "spending_limit_medium": 108.96383249202847,
  "spending_limit_long": 82.20477073851065,
  "overspending_per_diem_multiplier": 0.7242716664529694,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:23 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 0 (0.00%)
Close Matches (<= $1.00): 1 (0.10%)
Average Abs. Error:    $532.76
    --- Top 5 High-Error Cases ---
Case #520: Input: (d:14, m:481, r:$939.99)
  Expected: $877.17, Got: $2415.11, Error: $1537.94
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1130.20, Error: $1149.62
Case #646: Input: (d:14, m:1153, r:$346.58)
  Expected: $1292.93, Got: $2403.57, Error: $1110.64
Case #389: Input: (d:14, m:296, r:$485.68)
  Expected: $924.90, Got: $1995.34, Error: $1070.44
Case #247: Input: (d:2, m:18, r:$2503.46)
  Expected: $1206.95, Got: $163.67, Error: $1043.28
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:23 PM CDT 2025
    **Model:** `v5_tuned_logic`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5056,
  "per_diem_medium": 140,
  "per_diem_long": 90.0106,
  "mileage_rate_short": 0.619,
  "mileage_rate_medium": 0.6533,
  "mileage_rate_long": 0.5001,
  "receipt_pct_short": 0.5266,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3244,
  "receipt_min_threshold": 10,
  "spending_limit_short": 75,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.4959,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:23 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $621.81
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $815.55, Error: $1464.27
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $869.69, Error: $1344.95
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $829.06, Error: $1290.77
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $857.06, Error: $1275.79
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $690.53, Error: $1271.43
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:24 PM CDT 2025
    **Model:** `v6_refined_logic`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.51233294067383,
  "per_diem_medium": 140,
  "per_diem_long": 90.01927009162902,
  "mileage_rate_short": 0.629240478515625,
  "mileage_rate_medium": 0.6533805664062501,
  "mileage_rate_long": 0.5001158691406251,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3242718261718754,
  "receipt_min_threshold": 10,
  "spending_limit_short": 75,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.5959,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:24 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 6 (0.60%)
Average Abs. Error:    $578.69
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $878.61, Error: $1401.21
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $941.76, Error: $1272.88
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $892.12, Error: $1227.71
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $920.12, Error: $1212.73
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $753.58, Error: $1208.38
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:24 PM CDT 2025
    **Model:** `v7_final_model`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5123,
  "per_diem_medium": 140,
  "per_diem_long": 90.0193,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.6534,
  "mileage_rate_long": 0.5001,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3243,
  "receipt_min_threshold": 10,
  "spending_limit_short": 75,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_per_diem_multiplier": 0.6959,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:24 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 6 (0.60%)
Average Abs. Error:    $537.13
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $941.61, Error: $1338.21
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1013.76, Error: $1200.88
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $955.11, Error: $1164.72
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $983.12, Error: $1149.73
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $816.59, Error: $1145.37
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:25 PM CDT 2025
    **Model:** `v8_iter_1`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5123,
  "per_diem_medium": 140,
  "per_diem_long": 90.0193,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.6534,
  "mileage_rate_long": 0.5001,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3243,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:25 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 2 (0.20%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.31
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $995.49, Error: $1284.33
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1075.33, Error: $1139.31
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1008.99, Error: $1110.84
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1037.00, Error: $1095.85
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $870.46, Error: $1091.50
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:25 PM CDT 2025
    **Model:** `v9_iter_2`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5125,
  "per_diem_medium": 140,
  "per_diem_long": 90.0195,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.655,
  "mileage_rate_long": 0.5001,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3243,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:25 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 8 (0.80%)
Average Abs. Error:    $501.21
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $995.49, Error: $1284.33
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1075.33, Error: $1139.31
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1008.99, Error: $1110.84
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1037.00, Error: $1095.85
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $870.46, Error: $1091.50
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:26 PM CDT 2025
    **Model:** `v10_iter_3`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5155,
  "per_diem_medium": 140,
  "per_diem_long": 90.0283,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.655,
  "mileage_rate_long": 0.5011,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3241,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:26 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 6 (0.60%)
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
  Expected: $1961.96, Got: $871.27, Error: $1090.69
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:26 PM CDT 2025
    **Model:** `v11_iter_4`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5156,
  "per_diem_medium": 140,
  "per_diem_long": 90.0379,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.503,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3476,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:26 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 7 (0.70%)
Average Abs. Error:    $493.06
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1007.52, Error: $1272.30
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1088.72, Error: $1125.92
Case #669: Input: (d:7, m:1033, r:$1013.03)
  Expected: $2119.83, Got: $1021.10, Error: $1098.73
Case #327: Input: (d:7, m:1089, r:$1026.25)
  Expected: $2132.85, Got: $1049.27, Error: $1083.58
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $881.77, Error: $1080.19
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:27 PM CDT 2025
    **Model:** `v12_iter_5`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 122.76279531275246,
  "per_diem_medium": 133.42397468872082,
  "per_diem_long": 97.91891422293882,
  "mileage_rate_short": 0.8018080931548895,
  "mileage_rate_medium": 0.7535602508894108,
  "mileage_rate_long": 0.5756826927301997,
  "receipt_pct_short": 0.4632467710284274,
  "receipt_pct_medium": 0.7306204001890799,
  "receipt_pct_long": 0.27973485535840653,
  "receipt_min_threshold": 10.90409253462241,
  "spending_limit_short": 61.3649774102782,
  "spending_limit_medium": 91.61515539375765,
  "spending_limit_long": 124.14584742252819,
  "overspending_per_diem_multiplier": 1.1045272992238364,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:27 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 2 (0.20%)
Average Abs. Error:    $336.84
    --- Top 5 High-Error Cases ---
Case #520: Input: (d:14, m:481, r:$939.99)
  Expected: $877.17, Got: $1910.72, Error: $1033.55
Case #264: Input: (d:1, m:9, r:$2246.28)
  Expected: $1120.22, Got: $142.81, Error: $977.41
Case #352: Input: (d:1, m:43, r:$2149.22)
  Expected: $1134.47, Got: $170.07, Error: $964.40
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1336.22, Error: $943.60
Case #155: Input: (d:1, m:123, r:$2076.65)
  Expected: $1171.68, Got: $234.22, Error: $937.46
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:27 PM CDT 2025
    **Model:** `v13_iter_6`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 99.92556022135598,
  "per_diem_medium": 128.99696472566265,
  "per_diem_long": 101.12096179387324,
  "mileage_rate_short": 0.6174330176495388,
  "mileage_rate_medium": 0.7450906883688663,
  "mileage_rate_long": 0.6099067828200958,
  "receipt_pct_short": 0.3713618256727341,
  "receipt_pct_medium": 0.8254986956148969,
  "receipt_pct_long": 0.1773182684063603,
  "receipt_min_threshold": 11.769525436771467,
  "spending_limit_short": 57.83592223800568,
  "spending_limit_medium": 80.82931037428835,
  "spending_limit_long": 96.30656683024061,
  "overspending_per_diem_multiplier": 1.1364833448327545,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "efficiency_spending_interaction_factor": 0.14495974438854473
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 05:38:27 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 0 (0.00%)
Close Matches (<= $1.00): 0 (0.00%)
Average Abs. Error:    $334.02
    --- Top 5 High-Error Cases ---
Case #264: Input: (d:1, m:9, r:$2246.28)
  Expected: $1120.22, Got: $119.12, Error: $1001.10
Case #520: Input: (d:14, m:481, r:$939.99)
  Expected: $877.17, Got: $1875.81, Error: $998.64
Case #352: Input: (d:1, m:43, r:$2149.22)
  Expected: $1134.47, Got: $140.12, Error: $994.35
Case #638: Input: (d:1, m:170, r:$2452.85)
  Expected: $1209.08, Got: $218.54, Error: $990.54
Case #155: Input: (d:1, m:123, r:$2076.65)
  Expected: $1171.68, Got: $189.52, Error: $982.16
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:28 PM CDT 2025
    **Model:** `v14_iter_7`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 96.73529132880573,
  "per_diem_medium": 134.1713208515581,
  "per_diem_long": 83.5336753196984,
  "mileage_rate_short": 0.8940404871722595,
  "mileage_rate_medium": 0.8409554389375153,
  "mileage_rate_long": 0.6336611033074859,
  "receipt_pct_short": 0.46707992544740373,
  "receipt_pct_medium": 0.6879938495361817,
  "receipt_pct_long": 0.304448289830246,
  "receipt_min_threshold": 11.721013749288733,
  "spending_limit_short": 61.03081556192962,
  "spending_limit_medium": 93.70528302475873,
  "spending_limit_long": 93.3071935281515,
  "overspending_per_diem_multiplier": 0.5805798537559419,
  "efficiency_bonus_short": 100.29324718243765,
  "efficiency_bonus_medium": 91.5132074982267,
  "efficiency_bonus_long": 100.05904557125082,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "efficiency_spending_interaction_factor": 0.12548999262491273
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 05:38:28 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 3 (0.30%)
Average Abs. Error:    $555.48
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $977.06, Error: $1302.76
Case #513: Input: (d:8, m:1025, r:$1031.33)
  Expected: $2214.64, Got: $1037.61, Error: $1177.03
Case #956: Input: (d:7, m:756, r:$1473.59)
  Expected: $1961.96, Got: $818.60, Error: $1143.36
Case #935: Input: (d:7, m:759, r:$1694.02)
  Expected: $1960.92, Got: $820.49, Error: $1140.43
Case #464: Input: (d:7, m:336, r:$1843.58)
  Expected: $1691.68, Got: $552.42, Error: $1139.26
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:28 PM CDT 2025
    **Model:** `v15_iter_8`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 121.642484573773,
  "per_diem_medium": 159.30067012422205,
  "per_diem_long": 91.97020547305135,
  "mileage_rate_short": 0.5834080175493476,
  "mileage_rate_medium": 0.5090605658034635,
  "mileage_rate_long": 0.418780413331169,
  "receipt_pct_short": 0.218713453370422,
  "receipt_pct_medium": 0.7746755805866132,
  "receipt_pct_long": 0.277441504843576,
  "receipt_min_threshold": 10.085286067532172,
  "spending_limit_short": 61.74877945220363,
  "spending_limit_medium": 107.23436949163613,
  "spending_limit_long": 90.51388214803757,
  "overspending_penalty_rate": 0.2825194261692064,
  "efficiency_bonus_short": 117.60596985788412,
  "efficiency_bonus_medium": 98.64122435328082,
  "efficiency_bonus_long": 119.96352034723571,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "efficiency_spending_interaction_factor": 0.08161126913669697
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 05:38:28 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 1 (0.10%)
Average Abs. Error:    $611.57
    --- Top 5 High-Error Cases ---
Case #638: Input: (d:1, m:170, r:$2452.85)
  Expected: $1209.08, Got: $-454.71, Error: $1663.79
Case #247: Input: (d:2, m:18, r:$2503.46)
  Expected: $1206.95, Got: $-418.60, Error: $1625.55
Case #264: Input: (d:1, m:9, r:$2246.28)
  Expected: $1120.22, Got: $-490.28, Error: $1610.50
Case #352: Input: (d:1, m:43, r:$2149.22)
  Expected: $1134.47, Got: $-443.02, Error: $1577.49
Case #934: Input: (d:3, m:334, r:$2449.89)
  Expected: $1472.53, Got: $-80.01, Error: $1552.54
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:29 PM CDT 2025
    **Model:** `v16_iter_9`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 104.75012842964172,
  "per_diem_medium": 114.5043502750017,
  "per_diem_long": 94.21777433831014,
  "mileage_rate_short": 0.586433911631046,
  "mileage_rate_medium": 0.9946318715593546,
  "mileage_rate_long": 0.33173124305024415,
  "receipt_pct_short": 0.49507077165122904,
  "receipt_pct_medium": 0.37224582856210786,
  "receipt_pct_long": 0.3315664837798981,
  "receipt_min_threshold": 8.71214556751612,
  "spending_limit_short": 54.00136242317784,
  "spending_limit_medium": 110.72209168932989,
  "spending_limit_long": 111.64635413532324,
  "overspending_penalty_rate": 0.40792874475345237,
  "overspending_receipt_pct_multiplier": 0.6676139763296127,
  "efficiency_bonus_short": 111.20229836809162,
  "efficiency_bonus_medium": 88.25875945718701,
  "efficiency_bonus_long": 99.68874003306247,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "efficiency_spending_interaction_factor": 0.06654852683846835
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 05:38:29 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 4 (0.40%)
Average Abs. Error:    $410.14
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1091.71, Error: $1188.11
Case #638: Input: (d:1, m:170, r:$2452.85)
  Expected: $1209.08, Got: $36.60, Error: $1172.48
Case #264: Input: (d:1, m:9, r:$2246.28)
  Expected: $1120.22, Got: $-41.83, Error: $1162.05
Case #352: Input: (d:1, m:43, r:$2149.22)
  Expected: $1134.47, Got: $-14.38, Error: $1148.85
Case #247: Input: (d:2, m:18, r:$2503.46)
  Expected: $1206.95, Got: $70.31, Error: $1136.64
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:29 PM CDT 2025
    **Model:** `v17_iter_10`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 103.39499490805615,
  "per_diem_medium": 166.3177696430017,
  "per_diem_long": 86.04176323095356,
  "mileage_rate_short": 0.7847792485854517,
  "mileage_rate_medium": 0.4809400866214234,
  "mileage_rate_long": 0.4725352329588835,
  "receipt_pct_short": 0.5866370821183899,
  "receipt_pct_medium": 0.8788790608561448,
  "receipt_pct_long": 0.39352824273616205,
  "receipt_min_threshold": 11.902376790691449,
  "spending_limit_short": 48.33256035718176,
  "spending_limit_medium": 112.85290479304388,
  "spending_limit_long": 124.2749848713815,
  "overspending_penalty_rate": 0.2555397850897793,
  "overspending_receipt_pct_multiplier": 0.49822184470855474,
  "efficiency_bonus_short": 115.8966356281908,
  "efficiency_bonus_medium": 112.5128710276493,
  "efficiency_bonus_long": 80.09311558631649,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "efficiency_spending_interaction_factor": 0.1338583370859648
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 05:38:29 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 0 (0.00%)
Close Matches (<= $1.00): 2 (0.20%)
Average Abs. Error:    $314.69
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $1229.82, Error: $1050.00
Case #358: Input: (d:5, m:966, r:$359.51)
  Expected: $927.98, Got: $1925.02, Error: $997.04
Case #167: Input: (d:5, m:1076, r:$190.33)
  Expected: $879.65, Got: $1829.63, Error: $949.98
Case #520: Input: (d:14, m:481, r:$939.99)
  Expected: $877.17, Got: $1801.86, Error: $924.69
Case #152: Input: (d:4, m:69, r:$2321.49)
  Expected: $322.00, Got: $1237.11, Error: $915.11
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:30 PM CDT 2025
    **Model:** `v18_iter_11`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5157,
  "per_diem_medium": 140,
  "per_diem_long": 90.0799,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5037,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3389,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_penalty_rate": 0.5,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:30 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 4 (0.40%)
Average Abs. Error:    $712.12
    --- Top 5 High-Error Cases ---
Case #638: Input: (d:1, m:170, r:$2452.85)
  Expected: $1209.08, Got: $-986.95, Error: $2196.03
Case #247: Input: (d:2, m:18, r:$2503.46)
  Expected: $1206.95, Got: $-975.37, Error: $2182.32
Case #264: Input: (d:1, m:9, r:$2246.28)
  Expected: $1120.22, Got: $-984.96, Error: $2105.18
Case #934: Input: (d:3, m:334, r:$2449.89)
  Expected: $1472.53, Got: $-617.25, Error: $2089.78
Case #393: Input: (d:3, m:139, r:$2428.89)
  Expected: $1345.66, Got: $-729.44, Error: $2075.10
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:30 PM CDT 2025
    **Model:** `v19_iter_12`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 93.93519260971989,
  "per_diem_medium": 147.32242879605846,
  "per_diem_long": 85.6770582873966,
  "mileage_rate_short": 0.5419280205753727,
  "mileage_rate_medium": 0.6183147211892045,
  "mileage_rate_long": 0.5376367413163887,
  "receipt_pct_short": 0.5285005580492468,
  "receipt_pct_medium": 0.7423257006254748,
  "receipt_pct_long": 0.2683820369896467,
  "receipt_min_threshold": 8.899475941920524,
  "spending_limit_short": 56.062032958530196,
  "spending_limit_medium": 84.25375709088156,
  "spending_limit_long": 124.65453568057109,
  "overspending_penalty_rate": 0.3241813983337135,
  "overspending_receipt_pct_multiplier": 0.5067578042466444,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:30 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 4 (0.40%)
Average Abs. Error:    $384.16
    --- Top 5 High-Error Cases ---
Case #638: Input: (d:1, m:170, r:$2452.85)
  Expected: $1209.08, Got: $66.00, Error: $1143.08
Case #264: Input: (d:1, m:9, r:$2246.28)
  Expected: $1120.22, Got: $-9.61, Error: $1129.83
Case #352: Input: (d:1, m:43, r:$2149.22)
  Expected: $1134.47, Got: $14.28, Error: $1120.19
Case #247: Input: (d:2, m:18, r:$2503.46)
  Expected: $1206.95, Got: $92.88, Error: $1114.07
Case #155: Input: (d:1, m:123, r:$2076.65)
  Expected: $1171.68, Got: $61.73, Error: $1109.95
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:31 PM CDT 2025
    **Model:** `v20_iter_13`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 102.5157,
  "per_diem_medium": 140,
  "per_diem_long": 90.0799,
  "mileage_rate_short": 0.6292,
  "mileage_rate_medium": 0.7,
  "mileage_rate_long": 0.5037,
  "receipt_pct_short": 0.4,
  "receipt_pct_medium": 0.6,
  "receipt_pct_long": 0.3389,
  "receipt_min_threshold": 10,
  "spending_limit_short": 60,
  "spending_limit_medium": 100,
  "spending_limit_long": 105,
  "overspending_penalty_rate": 0.5,
  "overspending_receipt_pct_multiplier": 0.5,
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
    --- Automated Experiment Run: Thu Jul 31 05:38:31 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 4 (0.40%)
Average Abs. Error:    $507.44
    --- Top 5 High-Error Cases ---
Case #638: Input: (d:1, m:170, r:$2452.85)
  Expected: $1209.08, Got: $-496.38, Error: $1705.46
Case #247: Input: (d:2, m:18, r:$2503.46)
  Expected: $1206.95, Got: $-474.68, Error: $1681.63
Case #264: Input: (d:1, m:9, r:$2246.28)
  Expected: $1120.22, Got: $-535.71, Error: $1655.93
Case #352: Input: (d:1, m:43, r:$2149.22)
  Expected: $1134.47, Got: $-485.19, Error: $1619.66
Case #934: Input: (d:3, m:334, r:$2449.89)
  Expected: $1472.53, Got: $-127.27, Error: $1599.80
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:31 PM CDT 2025
    **Model:** `v21_iter_14`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 93.97355029483514,
  "per_diem_medium": 137.31636852498292,
  "per_diem_long": 82.02753220183523,
  "mileage_rate_short": 0.6948925584542907,
  "mileage_rate_medium": 0.4880521508572413,
  "mileage_rate_long": 0.6632845379979229,
  "receipt_pct_short": 0.3332770570483112,
  "receipt_pct_medium": 0.695278829017115,
  "receipt_pct_long": 0.46161877075800817,
  "receipt_min_threshold": 11.59715360837982,
  "spending_limit_short": 48.18736194164779,
  "spending_limit_medium": 106.4256345169103,
  "spending_limit_long": 110.39633954994193,
  "overspending_penalty_rate": 0.5905653930011199,
  "overspending_receipt_pct_multiplier": 0.35873380467203514,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "efficiency_spending_interaction_factor": 0.14839195186652515
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 05:38:31 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 3 (0.30%)
Average Abs. Error:    $592.86
    --- Top 5 High-Error Cases ---
Case #247: Input: (d:2, m:18, r:$2503.46)
  Expected: $1206.95, Got: $-921.78, Error: $2128.73
Case #638: Input: (d:1, m:170, r:$2452.85)
  Expected: $1209.08, Got: $-914.74, Error: $2123.82
Case #264: Input: (d:1, m:9, r:$2246.28)
  Expected: $1120.22, Got: $-929.33, Error: $2049.55
Case #934: Input: (d:3, m:334, r:$2449.89)
  Expected: $1472.53, Got: $-554.51, Error: $2027.04
Case #393: Input: (d:3, m:139, r:$2428.89)
  Expected: $1345.66, Got: $-680.13, Error: $2025.79
    ```


    ## Automated Experiment Run: Thu Jul 31 05:38:32 PM CDT 2025
    **Model:** `v22_iter_15`
    **Configuration:**
    ```json
    {
  "duration_tier_medium": 4,
  "duration_tier_long": 7,
  "per_diem_short": 106.17113878505673,
  "per_diem_medium": 155.38529065292968,
  "per_diem_long": 81.13346213157132,
  "mileage_rate_short": 0.32210479069811976,
  "mileage_rate_medium": 0.8378135756957228,
  "mileage_rate_long": 0.4311504320796645,
  "receipt_pct_short": 0.599044979486861,
  "receipt_pct_medium": 0.7555996303781435,
  "receipt_pct_long": 0.18367938888942406,
  "receipt_min_threshold": 9.078054054603841,
  "spending_limit_short": 52.03714679813107,
  "spending_limit_medium": 83.20172038898593,
  "spending_limit_long": 100.80046292602832,
  "overspending_penalty_rate": 0.3296090388986817,
  "overspending_receipt_pct_multiplier": 0.7089036231792829,
  "efficiency_bonus_amount": 100,
  "efficiency_bonus_min_miles_per_day": 180,
  "efficiency_bonus_max_miles_per_day": 220,
  "sweet_spot_combo_bonus_amount": 200,
  "sweet_spot_combo_days": 5,
  "sweet_spot_combo_min_miles_per_day": 180,
  "sweet_spot_combo_max_spending_per_day": 100,
  "interaction_factor_short": 0.1,
  "interaction_factor_medium": 0.1,
  "interaction_factor_long": 0.1
}
    ```
    **Analysis:**
    This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation.
    **Results:**
    ```
    --- Automated Experiment Run: Thu Jul 31 05:38:32 PM CDT 2025 Evaluation Results ---
Total Cases:       1000
Exact Matches (<= $0.01): 1 (0.10%)
Close Matches (<= $1.00): 5 (0.50%)
Average Abs. Error:    $456.04
    --- Top 5 High-Error Cases ---
Case #149: Input: (d:7, m:1006, r:$1181.33)
  Expected: $2279.82, Got: $998.78, Error: $1281.04
Case #167: Input: (d:5, m:1076, r:$190.33)
  Expected: $879.65, Got: $2122.79, Error: $1243.14
Case #358: Input: (d:5, m:966, r:$359.51)
  Expected: $927.98, Got: $2158.17, Error: $1230.19
Case #807: Input: (d:7, m:381, r:$2342.27)
  Expected: $1705.24, Got: $497.75, Error: $1207.49
Case #781: Input: (d:7, m:300, r:$2417.85)
  Expected: $1634.04, Got: $447.75, Error: $1186.29
    ```
