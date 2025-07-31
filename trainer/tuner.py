import json
import os
import sys
import copy
import argparse
import random
# Add project root to path to allow imports like trainer.runner
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from trainer.runner import load_cases, load_model_module, run_evaluation
from trainer.reporter import generate_report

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
    
    # This list will hold data from every trial run for later analysis.
    all_trials_data = []
    # 5. Iterate through multiple passes of tuning
    num_passes = 20
    MAX_ITERATIONS_PER_PARAM = 1000
    param_names = list(experiment_params.keys())
    def is_better(res1, res2):
        """Returns True if res1 is better than res2, False otherwise."""
        if not res1:
            return False
        if not res2:
            return True
        # Tuples are compared element by element.
        # We want to maximize exact and close matches, and minimize error.
        # By negating avg_error, we can just check for the greater tuple.
        score1 = (res1['exact_matches'], res1['close_matches'], -res1['avg_error'])
        score2 = (res2['exact_matches'], res2['close_matches'], -res2['avg_error'])
        return score1 > score2
    for i in range(num_passes):
        print(f"\n--- Starting Tuning Pass {i + 1}/{num_passes} ---", file=sys.stderr)
        random.shuffle(param_names)
        print(f"Tuning Order: {', '.join(param_names)}", file=sys.stderr)
        # Iterate through each parameter and tune it with a walking algorithm
        for param_name in param_names:
            param_info = experiment_params[param_name]
            min_val, max_val = param_info['min'], param_info['max']
            step = param_info['initial_step']
            print(f"--- Tuning Parameter: {param_name} (start val: {best_config.get(param_name, 'N/A'):.4f}) ---", file=sys.stderr)
            # Iteratively walk the parameter to find its optimal value
            for iter_num in range(MAX_ITERATIONS_PER_PARAM):
                current_value = best_config[param_name]
                # Probe in both directions from the current best value
                value_up = min(max_val, current_value + step)
                value_down = max(min_val, current_value - step)
                config_up = copy.deepcopy(best_config)
                config_up[param_name] = value_up
                
                config_down = copy.deepcopy(best_config)
                config_down[param_name] = value_down
                # Avoid re-evaluating the same config if we are at a boundary
                result_up = run_evaluation(model_name, config_up, test_cases) if config_up != best_config else None
                result_down = run_evaluation(model_name, config_down, test_cases) if config_down != best_config else None
                
                # Systematically collect data from every single evaluation run.
                if result_up:
                    all_trials_data.append({
                        'pass': i + 1,
                        'param_name': param_name,
                        'value': value_up,
                        'exact_matches': result_up['exact_matches'],
                        'close_matches': result_up['close_matches'],
                        'avg_error': result_up['avg_error'],
                    })
                if result_down:
                    all_trials_data.append({
                        'pass': i + 1,
                        'param_name': param_name,
                        'value': value_down,
                        'exact_matches': result_down['exact_matches'],
                        'close_matches': result_down['close_matches'],
                        'avg_error': result_down['avg_error'],
                    })
                # Determine the best result from the two probes (up or down)
                best_probe_res, best_probe_cfg = (result_up, config_up) if is_better(result_up, result_down) else (result_down, config_down)
                
                # Check if the best probe is better than our overall best
                if is_better(best_probe_res, best_result):
                    new_value = best_probe_cfg[param_name]
                    print(f"  ({iter_num+1:3d}) Improving {param_name}: {current_value:.4f} -> {new_value:.4f} (step: {step:.4f}) | New Best: E={best_probe_res['exact_matches']}, C={best_probe_res['close_matches']}, AE=${best_probe_res['avg_error']:.2f}", file=sys.stderr)
                    best_result = best_probe_res
                    best_config = best_probe_cfg
                else:
                    # If we didn't improve, reduce the step size and try again
                    step /= 2.0
                    # Stop if step size becomes negligible
                    if step < 1e-6:
                        print(f"  Final value for {param_name}: {best_config[param_name]:.4f}. Step size negligible.", file=sys.stderr)
                        break
    # 6. Output the final results
    print("\n--- Multi-Pass OAT Tuning Complete ---", file=sys.stderr)
    print("Initial performance:", file=sys.stderr)
    print(f"  Exact: {initial_result['exact_matches']}, Close: {initial_result['close_matches']}, Avg Error: ${initial_result['avg_error']:.2f}", file=sys.stderr)
    print(f"Best performing configuration found after {num_passes} passes:", file=sys.stderr)
    print(f"  Exact: {best_result['exact_matches']}, Close: {best_result['close_matches']}, Avg Error: ${best_result['avg_error']:.2f}", file=sys.stderr)
    
    # 7. Generate sensitivity report from all trial data
    print("\n--- Generating Sensitivity Report ---", file=sys.stderr)
    generate_report(all_trials_data, 'tuning_sensitivity_report.md')
    print("Tuning sensitivity report created at 'tuning_sensitivity_report.md'", file=sys.stderr)

    output = {
        'best_performance': best_result,
        'best_config': best_config
    }
    print(json.dumps(output, indent=2), end='')

if __name__ == "__main__":
    main()
