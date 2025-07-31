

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
