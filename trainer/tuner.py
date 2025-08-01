# trainer/tuner.py
# This script performs hyperparameter tuning for a given model.
import json
import sys
import os
import random
import argparse
from copy import deepcopy
# Add project root to path to allow for module imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from trainer.runner import load_model_module, load_cases, filter_cases
from trainer.reporter import generate_tuning_report

def get_hyperparameter_search_space(config):
    """
    Defines the search space for hyperparameters based on the model's config.
    """
    space = {}
    tunable_params = [
        'per_diem_short', 'per_diem_medium', 'per_diem_long',
        'mileage_rate_short', 'mileage_rate_medium', 'mileage_rate_long',
        'receipt_pct_short', 'receipt_pct_medium', 'receipt_pct_long',
        'receipt_min_threshold',
        'spending_limit_short', 'spending_limit_medium', 'spending_limit_long',
        'overspending_per_diem_multiplier',
        'efficiency_bonus_short', 'efficiency_bonus_medium', 'efficiency_bonus_long',
        'overspending_penalty_rate', 'overspending_receipt_pct_multiplier',
        'efficiency_spending_interaction_factor'
    ]
    for key in tunable_params:
        if key in config:
            value = config[key]
            if isinstance(value, (int, float)):
                multiplier = 0.2
                if 'rate' in key or 'pct' in key or 'multiplier' in key or 'factor' in key:
                    multiplier = 0.5  # Wider search for sensitive params
                
                low = value * (1 - multiplier)
                high = value * (1 + multiplier)
                if low == high:  # Handle zero or small values
                    low = value - 0.1
                    high = value + 0.1
                space[key] = (low, high)
    return space

def run_trial(model_func, config, cases):
    """
    Runs a single evaluation trial for a given configuration.
    This logic is similar to trainer/evaluate.py.
    """
    num_cases = len(cases)
    exact_matches = 0
    close_matches = 0
    total_absolute_error = 0.0
    for case in cases:
        try:
            actual = model_func(case.days, case.miles, case.receipts, config)
            error = abs(actual - case.expected)
            total_absolute_error += error
            if error <= 0.01:
                exact_matches += 1
            if error <= 1.00:
                close_matches += 1
        except Exception:
            # Ignore errors during calculation for a single case in a trial
            pass
    avg_error = total_absolute_error / num_cases if num_cases > 0 else 0
    
    return {
        'total_cases': num_cases,
        'exact_matches': exact_matches,
        'close_matches': close_matches,
        'avg_error': avg_error,
    }

def run_tuning(model_name, num_trials=50, case_filter=None):
    """
    Runs hyperparameter tuning for a given model using random search.
    """
    model_module = load_model_module(model_name)
    if not model_module:
        sys.exit(1)
    try:
        get_config_func = getattr(model_module, 'get_config')
        base_config = get_config_func()
        model_func = getattr(model_module, 'calculate_reimbursement')
    except AttributeError as e:
        print(f"Error: Model '{model_name}' is missing a required function: {e}", file=sys.stderr)
        sys.exit(1)
    cases_path = os.path.join(os.path.dirname(__file__), '..', 'public_cases.json')
    cases = load_cases(cases_path)
    if not cases:
        print(f"Error: Could not load test cases from {cases_path}.", file=sys.stderr)
        sys.exit(1)
    # Apply the case filter if one was provided.
    if case_filter:
        original_case_count = len(cases)
        cases = filter_cases(cases, case_filter)
        print(f"Filtered cases from {original_case_count} to {len(cases)} using filter: '{case_filter}'", file=sys.stderr)
        if not cases:
            print("Error: Case filter resulted in zero test cases. Aborting.", file=sys.stderr)
            sys.exit(1)
            
    search_space = get_hyperparameter_search_space(base_config)
    all_trial_data = []
    
    # Establish baseline
    baseline_results = run_trial(model_func, base_config, cases)
    baseline_score = (baseline_results['exact_matches'] * 1000) + (baseline_results['close_matches'] * 10) - baseline_results['avg_error']
    best_performance = {**baseline_results, 'score': baseline_score}
    best_config = base_config
    for _ in range(num_trials - 1):
        trial_config = deepcopy(base_config)
        for param, (low, high) in search_space.items():
            if param in trial_config:
                if isinstance(trial_config[param], int) and low < high:
                    trial_config[param] = random.randint(int(low), int(high))
                else:
                    trial_config[param] = random.uniform(low, high)
        results = run_trial(model_func, trial_config, cases)
        score = (results['exact_matches'] * 1000) + (results['close_matches'] * 10) - results['avg_error']
        
        if score > best_performance['score']:
            best_performance = {**results, 'score': score}
            best_config = trial_config
        
        # Log data for sensitivity report
        for param, value in trial_config.items():
            if param in search_space:
                log_entry = {'param_name': param, 'value': value, **results, 'score': score}
                all_trial_data.append(log_entry)
    # Generate sensitivity report, but prevent it from crashing the script.
    try:
        if all_trial_data:
            generate_tuning_report(all_trial_data, 'tuning_sensitivity_report.md')
    except Exception as e:
        # This ensures that even if reporting fails, we still get the crucial JSON output.
        print(f"Warning: Failed to generate sensitivity report in tuner.py: {e}", file=sys.stderr)
    
    # Prepare the final JSON output for run_experiments.sh
    output_data = {
        'best_config': best_config,
        'best_performance': best_performance
    }
    
    print(json.dumps(output_data, indent=2))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run hyperparameter tuning for a given model.")
    parser.add_argument('model_name', type=str, help="The name of the model to tune (e.g., 'v3_configurable').")
    parser.add_argument('--case-filter', type=str, default=None, help="An optional expression to filter test cases (e.g., 'days > 6').")
    
    args = parser.parse_args()
    
    run_tuning(args.model_name, case_filter=args.case_filter)
