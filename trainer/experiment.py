import json
import os
import sys
import itertools
import copy
import argparse

# Add project root to path to allow imports like trainer.runner
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from trainer.runner import load_cases, load_model_module, run_evaluation

def generate_experiments(base_config, experiment_params):
    """
    Generates a sequence of configuration dictionaries for an experiment.

    :param dict base_config: The default configuration.
    :param dict experiment_params: A dict where keys are param names and values are lists of values to test.
    :return: A generator of configuration dictionaries.
    """
    param_names = list(experiment_params.keys())
    value_lists = list(experiment_params.values())

    for value_combination in itertools.product(*value_lists):
        new_config = copy.deepcopy(base_config)
        for i, param_name in enumerate(param_names):
            new_config[param_name] = value_combination[i]
        yield new_config

def main():
    """Main function to run the experiment."""
    parser = argparse.ArgumentParser(description="Run hyperparameter tuning for a given model.")
    parser.add_argument('model_name', type=str, help="The name of the model to test (e.g., 'v3_configurable').")
    args = parser.parse_args()

    model_name = args.model_name

    # 1. Load the model and its default config
    model_module = load_model_module(model_name)
    if not model_module:
        sys.exit(1)

    try:
        get_config_func = getattr(model_module, 'get_config')
        base_config = get_config_func()
    except AttributeError:
        print(f"Error: Model '{model_name}' is missing 'get_config' function.", file=sys.stderr)
        sys.exit(1)

    # 2. Load test cases
    cases_path = os.path.join(os.path.dirname(__file__), '..', 'public_cases.json')
    test_cases = load_cases(cases_path)
    if not test_cases:
        print("Error: Could not load test cases.", file=sys.stderr)
        sys.exit(1)

    # 3. Define the parameters to experiment with
    # This section can be modified to test different sets of parameters.
    experiment_params = {
        'per_diem_short': [95.0, 100.0, 105.0],
        'mileage_rate_long': [0.48, 0.50, 0.52],
        'receipt_min_threshold': [8.0, 10.0, 12.0],
        'overspending_per_diem_multiplier': [0.4, 0.5, 0.6]
    }

    num_combinations = len(list(itertools.product(*experiment_params.values())))
    print(f"--- Running Experiment on Model: {model_name} ---", file=sys.stderr)
    print(f"Base config loaded. Testing {num_combinations} combinations...", file=sys.stderr)

    best_result = None
    best_config = None

    # 4. Run the experiments
    for i, config_to_test in enumerate(generate_experiments(base_config, experiment_params)):
        print(f"Running combination {i + 1}/{num_combinations}...", file=sys.stderr)

        results = run_evaluation(model_name, config_to_test, test_cases)

        if results:
            # Determine the 'best' result: prioritize exact matches, then close matches, then lowest avg error.
            if best_result is None or \
               results['exact_matches'] > best_result['exact_matches'] or \
               (results['exact_matches'] == best_result['exact_matches'] and \
                results['close_matches'] > best_result['close_matches']) or \
               (results['exact_matches'] == best_result['exact_matches'] and \
                results['close_matches'] == best_result['close_matches'] and \
                results['avg_error'] < best_result['avg_error']):

                best_result = results
                best_config = config_to_test

    # 5. Output the best result as JSON to stdout
    if best_result:
        print("\n--- Experiment Complete ---", file=sys.stderr)
        print("Best performing configuration found:", file=sys.stderr)
        output = {
            'best_performance': best_result,
            'best_config': best_config
        }
        print(json.dumps(output, indent=2))
    else:
        print("Experiment failed to produce any results.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
