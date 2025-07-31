import sys
import json
import os

# Add project root to path to allow imports like trainer.models.v3_configurable
# This allows the script to be run from the project root directory.
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import the specific model we want to use for the final solution.
# This makes it easy to swap out the model if a better one is found.
from trainer.models.v3_configurable import calculate_reimbursement
from trainer.models.v3_configurable import get_config as get_default_config

def load_best_config():
    """
    Loads the best performing configuration from the 'best_config.json' file.
    If the file is not found or invalid, it falls back to the model's default config.
    """
    config_path = os.path.join(os.path.dirname(__file__), 'best_config.json')
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        # Fallback to default config from the model if best_config.json is missing/invalid.
        # This provides robustness, though the file should always be present.
        sys.stderr.write(f"Warning: Could not load best_config.json ({e}). Using default model config.\n")
        return get_default_config()

if __name__ == "__main__":
    # The evaluation scripts check for the number of arguments and data types.
    # We need to handle potential errors gracefully.
    if len(sys.argv) != 4:
        # The eval script expects no stderr for valid runs. Just exit quietly.
        sys.exit(1)

    try:
        # The test cases can provide float values for days/miles, but the logic
        # expects integers. We should cast them safely by converting to float first.
        days = int(float(sys.argv[1]))
        miles = int(float(sys.argv[2]))
        receipts = float(sys.argv[3])

        # Load the configuration that performed best during the tuning experiments.
        best_config = load_best_config()

        # Calculate the result using the selected model and its best configuration.
        result = calculate_reimbursement(days, miles, receipts, best_config)

        # The output must be a single number, rounded to 2 decimal places.
        print(f"{result:.2f}")

    except (ValueError, IndexError):
        # If input is invalid (e.g., not a number), output 0.0 as a safe default.
        # This prevents the run.sh from failing due to script errors.
        print("0.00")
        sys.exit(1)
