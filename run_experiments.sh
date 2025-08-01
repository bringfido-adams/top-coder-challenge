#!/bin/bash
# This script automates the process of:
# 1. Running hyperparameter tuning experiments for a given model.
# 2. Optionally saving the sensitivity report to a specified file.
# 3. Updating the solution's configuration file with the best parameters found.
# 4. Evaluating the performance of the model with the BEST parameters and appending a report to the plan.
set -e # Exit immediately if a command exits with a non-zero status.
# --- Configuration & Argument Parsing ---
# Check if a model name was provided.
if [ -z "$1" ]; then
    echo "Error: No model name provided. Please specify a model name as the first argument." >&2
    echo "Usage: ./run_experiments.sh <model_name> [output_report_filename] [--case-filter \"<filter_expression>\"]" >&2
    exit 1
fi
MODEL_NAME="$1"
shift # Consume model name
REPORT_FILENAME=""
TUNER_ARGS=()
# The next argument might be the optional report filename, but only if it doesn't start with a dash.
if [[ "$#" -gt 0 ]] && [[ "$1" != --* ]]; then
    REPORT_FILENAME="$1"
    shift
fi
# All remaining arguments are passed to the tuner script.
TUNER_ARGS=("$@")
EXPERIMENT_TITLE="Automated Experiment Run: $(date)"
ANALYSIS_TEXT="This report was generated automatically by run_experiments.sh. It evaluates the model's performance using the best configuration found during the hyperparameter tuning process. This optimal configuration has been saved to 'solution/best_config.json' and was used for this evaluation."
# --- Script Logic ---
echo "--- 1. Running Hyperparameter Tuning for model: ${MODEL_NAME} ---"
if [ ${#TUNER_ARGS[@]} -gt 0 ]; then
    echo "Passing extra arguments to tuner: ${TUNER_ARGS[*]}"
fi
# Run the tuning script and capture its JSON output.
best_result_json=$(python3 trainer/tuner.py "${MODEL_NAME}" "${TUNER_ARGS[@]}")
# Check for empty output.
if [ -z "$best_result_json" ]; then
    echo "Error: trainer/tuner.py produced no output. Aborting." >&2
    exit 1
fi
# Validate that the output is valid JSON before proceeding.
if ! echo "$best_result_json" | jq -e . >/dev/null 2>&1; then
    echo "Error: trainer/tuner.py did not produce valid JSON. Aborting. Output was:" >&2
    echo "$best_result_json" >&2
    exit 1
fi
# --- Sensitivity Report Handling ---
# The tuner script generates 'tuning_sensitivity_report.md'.
# If a second argument was provided to this script, rename the report.
if [ -n "$REPORT_FILENAME" ]; then
    if [ -f "tuning_sensitivity_report.md" ]; then
        echo "--- Saving sensitivity report to: ${REPORT_FILENAME} ---"
        mv tuning_sensitivity_report.md "${REPORT_FILENAME}"
        echo "Report saved."
    else
        echo "Warning: 'tuning_sensitivity_report.md' not found. Cannot save report." >&2
    fi
fi
# --- Performance Logging ---
echo "--- Logging performance to model_performance_tracker.jsonl ---"
echo "$best_result_json" | jq -c --arg model_name "$MODEL_NAME" '.best_performance + {model_name: $model_name}' >> model_performance_tracker.jsonl
echo "Performance logged."
echo "--- 2. Updating Best Configuration ---"
# Use jq to extract the 'best_config' object and overwrite the solution's config file.
echo "$best_result_json" | jq '.best_config' > solution/best_config.json
echo "Successfully updated 'solution/best_config.json' with the best performing parameters."
echo "--- 3. Evaluating and Generating Report (using BEST config) ---"
# Run the evaluation script, passing the newly found best config file.
# This ensures the report reflects the performance of the tuned parameters.
python3 trainer/evaluate.py \
    "${MODEL_NAME}" \
    --title "${EXPERIMENT_TITLE}" \
    --analysis "${ANALYSIS_TEXT}" \
    --config-file "solution/best_config.json" \
    --baseline-model "v23_v12_baseline"
echo ""
echo "--- ✅ Experiment and Evaluation Complete ---"
