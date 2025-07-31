#!/bin/bash

# This script automates the process of:
# 1. Running hyperparameter tuning experiments for a given model.
# 2. Updating the solution's configuration file with the best parameters found.
# 3. Evaluating the performance of the model and appending a report to the plan.

set -e # Exit immediately if a command exits with a non-zero status.

# --- Configuration ---
MODEL_NAME="v3_configurable"
EXPERIMENT_TITLE="Automated Experiment Run: $(date)"
# NOTE: The analysis text highlights a limitation in the current evaluation script.
ANALYSIS_TEXT="This report was generated automatically by run_experiments.sh. IMPORTANT: The current version of trainer/evaluate.py evaluates the model's DEFAULT configuration, not the best configuration found by the experiment. This report therefore shows the performance of the baseline parameters. The 'solution/best_config.json' file HAS been updated with the optimal parameters, which can be tested using './eval.sh'."

# --- Script Logic ---

echo "--- 1. Running Hyperparameter Tuning for model: ${MODEL_NAME} ---"
# Run the experiment script and capture its JSON output.
best_result_json=$(python3 trainer/experiment.py ${MODEL_NAME})

# Check for empty output.
if [ -z "$best_result_json" ]; then
    echo "Error: trainer/experiment.py produced no output. Aborting." >&2
    exit 1
fi

echo "--- 2. Updating Best Configuration ---"
# Use jq to extract the 'best_config' object and overwrite the solution's config file.
echo "$best_result_json" | jq '.best_config' > solution/best_config.json
echo "Successfully updated 'solution/best_config.json' with the best performing parameters."

echo "--- 3. Evaluating and Generating Report (using default config) ---"
echo "WARNING: The following report is for the model's DEFAULT config, not the best one just found."
echo "         'trainer/evaluate.py' should be updated to support loading 'solution/best_config.json'."

# Run the evaluation script. It will append a report to reverse-engineer-plan.md.
# As noted, this currently reports on the default config, not the one we just found.
python3 trainer/evaluate.py "${MODEL_NAME}" --title "${EXPERIMENT_TITLE}" --analysis "${ANALYSIS_TEXT}"

echo ""
echo "--- ✅ Experiment and Evaluation Complete ---"
echo "--- Best config saved to solution/best_config.json (test with ./eval.sh) ---"
echo "--- Default config report appended to reverse-engineer-plan.md ---"

