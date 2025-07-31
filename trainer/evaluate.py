import json
import sys
import os
import argparse
import textwrap
# Add the project root directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from trainer.runner import load_cases, load_model_module
def generate_report(model_name, config, results, high_error_cases, title, analysis):
    """
    Generates a markdown report from the evaluation results.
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
    
    # Combine everything into a markdown report
    report = textwrap.dedent(f"""
    ## {title}
    **Model:** `{model_name}`
    **Configuration:**
    ```json
    {config_str}
    ```
    **Analysis:**
    {analysis}
    **Results:**
    ```
    {results_summary.strip()}
    {high_error_summary.strip()}
    ```
    """)
    return report
def main():
    """Main function to evaluate a model and generate a report."""
    parser = argparse.ArgumentParser(description="Evaluate a reimbursement model, generate a report, and append it to the plan.")
    parser.add_argument('model_name', type=str, help="The name of the model to evaluate (e.g., 'v3_configurable').")
    parser.add_argument('--title', type=str, required=True, help="The title for the report section (e.g., 'Experiment 4: Testing Bonus Logic').")
    parser.add_argument('--analysis', type=str, required=True, help="A paragraph of analysis text to include in the report.")
    parser.add_argument('--config-file', type=str, help="Path to a JSON config file to use instead of the model's default.")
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
    # 3. Run evaluation and collect detailed results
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
            print(f"Error during calculation for model {args.model_name} with case {case}: {e}", file=sys.stderr)
    avg_error = total_absolute_error / num_cases if num_cases > 0 else 0
    
    results = {
        'model_name': args.model_name,
        'total_cases': num_cases,
        'exact_matches': exact_matches,
        'close_matches': close_matches,
        'avg_error': avg_error,
    }
    # Sort high-error cases by error descending
    high_error_cases.sort(key=lambda x: x[3], reverse=True)
    # 4. Generate and output the report
    report_content = generate_report(
        args.model_name,
        config,
        results,
        high_error_cases,
        args.title,
        args.analysis
    )
    
    # Print summary to stdout for immediate feedback
    print(f"--- Evaluation Summary for {args.model_name} ---")
    print(f"Exact Matches: {results['exact_matches']}/{results['total_cases']}")
    print(f"Average Error: ${results['avg_error']:.2f}")
    print("\nReport content generated. Appending to reverse-engineer-plan.md...")
    # 5. Append report to the plan file
    plan_filepath = os.path.join(os.path.dirname(__file__), '..', 'reverse-engineer-plan.md')
    try:
        with open(plan_filepath, 'a') as plan_file:
            plan_file.write("\n" + report_content)
        print("Successfully appended report to reverse-engineer-plan.md")
    except IOError as e:
        print(f"Error writing to {plan_filepath}: {e}", file=sys.stderr)
        sys.exit(1)
if __name__ == "__main__":
    main()
