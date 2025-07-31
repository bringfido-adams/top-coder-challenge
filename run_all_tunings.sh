#!/bin/bash
# This script orchestrates the tuning runs for multiple models sequentially.
# It calls run_experiments.sh for each specified model and saves a version-specific report.
set -e # Exit immediately if a command exits with a non-zero status.
# --- Model Configurations ---
MODELS=(
    "v3_configurable"
    "v5_tuned_logic"
    "v6_refined_logic"
    "v7_final_model"
    "v8_iter_1"
    "v9_iter_2"
    "v10_iter_3"
    "v11_iter_4"
    "v12_iter_5"
    "v13_iter_6"
    "v14_iter_7"
    "v15_iter_8"
    "v16_iter_9"
    "v17_iter_10"
    "v18_iter_11"
    "v19_iter_12"
    "v20_iter_13"
    "v21_iter_14"
    "v22_iter_15"
)
# --- Script Logic ---
echo "--- Starting Batch Tuning and Evaluation Process ---"
for model_name in "${MODELS[@]}"; do
    report_filename="tuning_sensitivity_report_${model_name}_results.md"
    echo ""
    echo "=================================================="
    echo "Processing model: ${model_name}"
    echo "Report will be saved to: ${report_filename}"
    echo "=================================================="
    
    ./run_experiments.sh "${model_name}" "${report_filename}"
    
    echo "--- Finished processing ${model_name} ---"
done
echo ""
echo "✅ All tuning runs completed successfully."

