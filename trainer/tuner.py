import json
import os
import sys
import copy
import argparse
import random
# Add project root to path to allow imports like trainer.runner
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from trainer.runner import load_cases, load_model_module, run_evaluation
def main():
    """Main function to run multi-pass one-at-a-time hyperparameter tuning."""
    parser = argparse.ArgumentParser(description="Run multi-pass one-at-a-time hyperparameter tuning for a given model.")
    parser.add_argument('model_name', type=str, help="The name of the model to test (e.g., 'v3_configurable').")
    args = parser.parse_args()
    model_name = args.model_name
    # 1. Load model and its default config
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
    experiment_params = {
        'per_diem_short': {'min': 80.0, 'max': 120.0, 'initial_step': 5.0},
        'per_diem_medium': {'min': 100.0, 'max': 140.0, 'initial_step': 5.0},
        'per_diem_long': {'min': 70.0, 'max': 110.0, 'initial_step': 5.0},
        'mileage_rate_short': {'min': 0.50, 'max': 0.70, 'initial_step': 0.02},
        'mileage_rate_medium': {'min': 0.50, 'max': 0.70, 'initial_step': 0.02},
        'mileage_rate_long': {'min': 0.40, 'max': 0.60, 'initial_step': 0.02},
        'receipt_pct_short': {'min': 0.4, 'max': 0.8, 'initial_step': 0.1},
        'receipt_pct_medium': {'min': 0.6, 'max': 0.9, 'initial_step': 0.1},
        'receipt_pct_long': {'min': 0.3, 'max': 0.7, 'initial_step': 0.1},
        'receipt_min_threshold': {'min': 0.0, 'max': 20.0, 'initial_step': 2.0},
        'overspending_per_diem_multiplier': {'min': 0.3, 'max': 0.8, 'initial_step': 0.1},
        'spending_limit_short': {'min': 60.0, 'max': 90.0, 'initial_step': 5.0},
        'spending_limit_medium': {'min': 100.0, 'max': 140.0, 'initial_step': 10.0},
        'spending_limit_long': {'min': 75.0, 'max': 105.0, 'initial_step': 5.0},
    }
    print(f"--- Running Multi-Pass One-at-a-Time (OAT) Tuning on Model: {model_name} ---", file=sys.stderr)
    # 4. Establish a baseline with the default configuration
    print("Establishing baseline performance with default config...", file=sys.stderr)
    best_config = copy.deepcopy(base_config)
    best_result = run_evaluation(model_name, best_config, test_cases)
    if not best_result:
        print("Error: Failed to get a baseline result.", file=sys.stderr)
        sys.exit(1)
    
    initial_result = copy.deepcopy(best_result)
    print(f"Baseline - Exact: {best_result['exact_matches']}, Close: {best_result['close_matches']}, Avg Error: ${best_result['avg_error']:.2f}\n", file=sys.stderr)
    # 5. Iterate through multiple passes of tuning
    num_passes = 20
    MAX_ITERATIONS_PER_PARAM = 1000
    param_names = list(experiment_params.keys())
    for i in range(num_passes):
        print(f"\n--- Starting Tuning Pass {i + 1}/{num_passes} ---", file=sys.stderr)
        random.shuffle(param_names)
        print(f"Tuning Order: {', '.join(param_names)}", file=sys.stderr)
        # Iterate through each parameter and tune it greedily
        for param_name in param_names:
            values_to_test = experiment_params[param_name]
            print(f"--- Tuning Parameter: {param_name} (current value: {best_config.get(param_name)}) ---", file=sys.stderr)
            
            for value in values_to_test:
                # Create a test config based on the current best, but with one parameter changed
                config_to_test = copy.deepcopy(best_config)
                config_to_test[param_name] = value
                # No need to re-test the current configuration
                if config_to_test == best_config:
                    continue
                results = run_evaluation(model_name, config_to_test, test_cases)
                if results:
                    is_better = False
                    if results['exact_matches'] > best_result['exact_matches'] or \
                       (results['exact_matches'] == best_result['exact_matches'] and \
                        results['close_matches'] > best_result['close_matches']) or \
                       (results['exact_matches'] == best_result['exact_matches'] and \
                        results['close_matches'] == best_result['close_matches'] and \
                        results['avg_error'] < best_result['avg_error']):
                        is_better = True
                    
                    print(f"  Testing {param_name} = {value:<8} -> Exact: {results['exact_matches']:<4} | Avg Error: ${results['avg_error']:.2f}", file=sys.stderr, end='')
                    if is_better:
                        print("  >> New best config found!", file=sys.stderr)
                        best_result = results
                        best_config = config_to_test
                    else:
                        print("", file=sys.stderr)
    # 6. Output the final results
    print("\n--- Multi-Pass OAT Tuning Complete ---", file=sys.stderr)
    print("Initial performance:", file=sys.stderr)
    print(f"  Exact: {initial_result['exact_matches']}, Close: {initial_result['close_matches']}, Avg Error: ${initial_result['avg_error']:.2f}", file=sys.stderr)
    print(f"Best performing configuration found after {num_passes} passes:", file=sys.stderr)
    print(f"  Exact: {best_result['exact_matches']}, Close: {best_result['close_matches']}, Avg Error: ${best_result['avg_error']:.2f}", file=sys.stderr)
    
    output = {
        'best_performance': best_result,
        'best_config': best_config
    }
    print(json.dumps(output, indent=2), end='')
if __name__ == "__main__":
    main()
