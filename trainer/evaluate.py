import json
import sys
import os
import argparse
import textwrap
from inspect import signature
# Add the project root directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from trainer.runner import load_cases, load_model_module
from trainer.reporter import generate_high_error_cluster_report

def generate_report(model_name, config, results, high_error_cases, title, analysis, baseline_results=None, baseline_high_error_cases=None):
    """
    Generates a markdown report from the evaluation results, with an optional
    regression analysis against a baseline model.
    """
    # Format the configuration for display
    config_str = json.dumps(config, indent=2)

    # Format the main results
    exact_pct = (results['exact_matches'] / results['total_cases']) * 100 if results['total_cases'] > 0 else 0
    close_pct = (results['close_matches'] / results['total_cases']) * 100 if results['total_cases'] > 0 else 0
    results_summary = textwrap.dedent(f"""
    --- {title} Evaluation Results ---
    Total Cases:       {results['total_cases']}
    Exact Matches (<= $0.01): {results['exact_matches']} ({exact_pct:.2f}%)
    Close Matches (<= $1.00): {results['close_matches']} ({close_pct:.2f}%)
    Average Abs. Error:    ${results['avg_error']:.2f}
    """)

    # Format high-error cases
    high_error_summary = "--- Top 5 High-Error Cases ---\n"
    if not high_error_cases:
        high_error_summary += "No high-error cases to display.\n"
    else:
        for case_num, case, actual, error in high_error_cases[:5]:
            case_str = f"Case #{case_num}: Input: (d:{case.days}, m:{case.miles}, r:${case.receipts:.2f})\n"
            result_str = f"  Expected: ${case.expected:.2f}, Got: ${actual:.2f}, Error: ${error:.2f}\n"
            high_error_summary += case_str + result_str

    # Generate regression analysis section if baseline is provided
    regression_analysis_section = ""
    if baseline_results:
        error_delta = results['avg_error'] - baseline_results['avg_error']
        error_comparison = "lower" if error_delta <= 0 else "higher"

        main_error_case_nums = {case[0] for case in high_error_cases}
        baseline_error_case_nums = {case[0] for case in baseline_high_error_cases} if baseline_high_error_cases is not None else set()

        new_failures_count = len(main_error_case_nums - baseline_error_case_nums)
        fixed_regressions_count = len(baseline_error_case_nums - main_error_case_nums)

        regression_summary = textwrap.dedent(f"""
        ### Regression Analysis vs. Baseline '{baseline_results['model_name']}'
        - **Average Error**: ${results['avg_error']:.2f} (vs. ${baseline_results['avg_error']:.2f}). This is **${abs(error_delta):.2f} {error_comparison}** than the baseline.
        - **Performance Changes on High-Error Cases**:
          - **New Failures**: This model introduced **{new_failures_count}** new high-error cases that the baseline handled correctly.
          - **Fixed Regressions**: This model fixed **{fixed_regressions_count}** high-error cases that were present in the baseline.
        """).strip()
        regression_analysis_section = f"\n\n{regression_summary}"

    # Combine main part into a markdown report
    report = textwrap.dedent(f"""
    ## {title}
    **Model:** `{model_name}`
    **Configuration:**
    ```json
    {config_str}
    ```
    **Analysis:**
    {analysis}{regression_analysis_section}

    **Results:**
    ```
    {results_summary.strip()}\n    {high_error_summary.strip()}
    ```
    """)

    # Generate and append the high-error cluster report
    cluster_analysis_report = generate_high_error_cluster_report(high_error_cases)

    return report + cluster_analysis_report

def evaluate_model(model_name, calculate_reimbursement_func, config, test_cases):
    """Runs a model against a set of test cases and returns performance metrics."""
    num_cases = len(test_cases)
    exact_matches = 0
    close_matches = 0
    total_absolute_error = 0.0
    high_error_cases = []
    for i, case in enumerate(test_cases):
        try:
            actual = calculate_reimbursement_func(case.days, case.miles, case.receipts, config)
            error = abs(actual - case.expected)
            
            total_absolute_error += error
            
            if error <= 0.01:
                exact_matches += 1
            
            if error <= 1.00:
                close_matches += 1
            
            if error > 1.00:
                high_error_cases.append((i + 1, case, actual, error))
        except Exception as e:
            print(f"Error during calculation for model {model_name} with case {case}: {e}", file=sys.stderr)
            
    avg_error = total_absolute_error / num_cases if num_cases > 0 else 0
    
    results = {
        'model_name': model_name,
        'total_cases': num_cases,
        'exact_matches': exact_matches,
        'close_matches': close_matches,
        'avg_error': avg_error,
    }
    # Sort high-error cases by error descending
    high_error_cases.sort(key=lambda x: x[3], reverse=True)
    
    return results, high_error_cases

def main():
    """Main function to evaluate a model, generate a report, or trace a single case."""
    parser = argparse.ArgumentParser(description="Evaluate a reimbursement model, generate a report, or trace a single case.")
    parser.add_argument('model_name', type=str, help="The name of the model to evaluate (e.g., 'v3_configurable').")
    
    # Arguments for standard evaluation (conditionally required)
    parser.add_argument('--title', type=str, help="The title for the report section (e.g., 'Experiment 4'). Required for evaluation.")
    parser.add_argument('--analysis', type=str, help="A paragraph of analysis text for the report. Required for evaluation.")
    parser.add_argument('--config-file', type=str, help="Path to a JSON config file to use instead of the model's default.")
    
    # New argument for tracing
    parser.add_argument('--trace-case', type=int, help="The case number (1-based) to trace. If used, reporting is skipped.")
    # New argument for baseline model comparison
    parser.add_argument('--baseline-model', type=str, help="An optional baseline model to compare against for regression testing.")
    args = parser.parse_args()
    
    # 1. Load model and config
    model_module = load_model_module(args.model_name)
    if not model_module:
        sys.exit(1)
    
    config = None
    if args.config_file:
        try:
            with open(args.config_file, 'r') as f:
                config = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Error loading config file '{args.config_file}': {e}", file=sys.stderr)
            sys.exit(1)
    
    try:
        if config is None:
            # Use model's default config if no file is provided
            get_config_func = getattr(model_module, 'get_config')
            config = get_config_func()
        calculate_reimbursement_func = getattr(model_module, 'calculate_reimbursement')
    except AttributeError as e:
        print(f"Error: Model '{args.model_name}' is missing a required function: {e}", file=sys.stderr)
        sys.exit(1)
    
    # 2. Load test cases
    cases_path = os.path.join(os.path.dirname(__file__), '..', 'public_cases.json')
    test_cases = load_cases(cases_path)
    if not test_cases:
        print("Error: Could not load test cases.", file=sys.stderr)
        sys.exit(1)
    
    # 3. Handle tracing if requested
    if args.trace_case:
        case_num = args.trace_case
        if not (1 <= case_num <= len(test_cases)):
            print(f"Error: Invalid case number. Must be between 1 and {len(test_cases)}.", file=sys.stderr)
            sys.exit(1)
        case = test_cases[case_num - 1]
        trace_log = []
        # Check if the function accepts the trace_log argument
        sig = signature(calculate_reimbursement_func)
        if 'trace_log' not in sig.parameters:
            print(f"Error: The 'calculate_reimbursement' function in model '{args.model_name}' does not support tracing.", file=sys.stderr)
            print("It must accept a 'trace_log' keyword argument.", file=sys.stderr)
            sys.exit(1)
        print(f"--- Tracing Case #{case_num} for Model: {args.model_name} ---")
        
        try:
            actual = calculate_reimbursement_func(case.days, case.miles, case.receipts, config, trace_log=trace_log)
        except Exception as e:
            print(f"\n--- ERROR DURING CALCULATION ---", file=sys.stderr)
            print(f"An error occurred while tracing case #{case_num}: {e}", file=sys.stderr)
            actual = 0.0 # Set a default value
        print("\n--- Calculation Trace ---")
        if not trace_log:
            print("No trace information was generated by the model.")
        else:
            for line in trace_log:
                print(line)
        print("\n--- Result ---")
        print(f"Input:    (d:{case.days}, m:{case.miles}, r:${case.receipts:.2f})")
        print(f"Expected: ${case.expected:.2f}")
        print(f"Actual:   ${actual:.2f}")
        print("--------------------")
        sys.exit(0)
    
    # 4. Handle standard evaluation (if not tracing)
    if not args.title or not args.analysis:
        parser.error("--title and --analysis are required for evaluation mode (when not using --trace-case).")
    
    # Evaluate main model
    main_results, main_high_error_cases = evaluate_model(
        args.model_name,
        calculate_reimbursement_func,
        config,
        test_cases
    )
    
    # Evaluate baseline model if provided
    baseline_results = None
    baseline_high_error_cases = None
    if args.baseline_model:
        baseline_model_module = load_model_module(args.baseline_model)
        if baseline_model_module:
            try:
                # Baselines use their default config
                get_baseline_config_func = getattr(baseline_model_module, 'get_config')
                baseline_config = get_baseline_config_func()
                baseline_calc_func = getattr(baseline_model_module, 'calculate_reimbursement')
                
                print(f"\n--- Evaluating Baseline Model: {args.baseline_model} ---")
                baseline_results, baseline_high_error_cases = evaluate_model(
                    args.baseline_model,
                    baseline_calc_func,
                    baseline_config,
                    test_cases
                )
                print(f"Baseline Exact Matches: {baseline_results['exact_matches']}/{baseline_results['total_cases']}")
                print(f"Baseline Average Error: ${baseline_results['avg_error']:.2f}\n")
            except Exception as e:
                print(f"Warning: Could not evaluate baseline model '{args.baseline_model}'. Error: {e}", file=sys.stderr)
    
    # 5. Generate and output the report for the MAIN model
    report_content = generate_report(
        args.model_name,
        config,
        main_results,
        main_high_error_cases,
        args.title,
        args.analysis,
        baseline_results,
        baseline_high_error_cases
    )
    
    # Print summary to stdout for immediate feedback
    print(f"--- Evaluation Summary for {args.model_name} ---")
    print(f"Exact Matches: {main_results['exact_matches']}/{main_results['total_cases']}")
    print(f"Average Error: ${main_results['avg_error']:.2f}")
    print("\nReport content generated. Appending to experiment-log.md...")
    
    # 6. Append report to the plan file
    plan_filepath = os.path.join(os.path.dirname(__file__), '..', 'experiment-log.md')
    try:
        with open(plan_filepath, 'a') as plan_file:
            plan_file.write("\n" + report_content)
        print("Successfully appended report to experiment-log.md")
    except IOError as e:
        print(f"Error writing to {plan_filepath}: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
