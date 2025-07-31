#!/bin/bash
# This script orchestrates the tuning runs for multiple models sequentially.
# It calls run_experiments.sh for each specified model and saves a version-specific report.

set -e # Exit immediately if a command exits with a non-zero status.

# --- Model Configurations ---
MODELS=("v5_tuned_logic" "v6_refined_logic" "v7_final_model")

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

