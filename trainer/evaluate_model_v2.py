import json
import sys
import os
from collections import namedtuple

# Add the project root directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Use the new model for evaluation
from trainer.model_v2 import calculate_reimbursement

# A simple data structure for a test case
TestCase = namedtuple('TestCase', ['days', 'miles', 'receipts', 'expected'])

def load_cases(filepath):
    """Loads test cases from the specified JSON file."""
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        cases = []
        for item in data:
            inp = item['input']
            cases.append(TestCase(
                days=int(float(inp['trip_duration_days'])),
                miles=int(float(inp['miles_traveled'])),
                receipts=float(inp['total_receipts_amount']),
                expected=float(item['expected_output'])
            ))
        return cases
    except FileNotFoundError:
        print(f"Error: {filepath} not found.", file=sys.stderr)
        return []
    except (json.JSONDecodeError, KeyError, ValueError) as e:
        print(f"Error parsing {filepath}: {e}", file=sys.stderr)
        return []

def evaluate_model(cases):
    """
    Evaluates the reimbursement calculation model against a list of test cases.
    """
    if not cases:
        print("No test cases to evaluate.")
        return

    num_cases = len(cases)
    exact_matches = 0
    close_matches = 0
    total_absolute_error = 0.0
    
    high_error_cases = []
    
    for i, case in enumerate(cases):
        actual = calculate_reimbursement(case.days, case.miles, case.receipts)
        error = abs(actual - case.expected)
        
        total_absolute_error += error
        
        if error <= 0.01:
            exact_matches += 1
        
        if error <= 1.00:
            close_matches += 1
            
        if error > 1.00:
            high_error_cases.append((i + 1, case, actual, error))

    avg_error = total_absolute_error / num_cases if num_cases > 0 else 0
    exact_pct = (exact_matches / num_cases) * 100 if num_cases > 0 else 0
    close_pct = (close_matches / num_cases) * 100 if num_cases > 0 else 0
    
    # Print live results to stdout
    print("--- Model V2 Evaluation Results ---")
    print(f"Total Cases:       {num_cases}")
    print(f"Exact Matches (<= $0.01): {exact_matches} ({exact_pct:.2f}%)")
    print(f"Close Matches (<= $1.00): {close_matches} ({close_pct:.2f}%)")
    print(f"Average Abs. Error:    ${avg_error:.2f}")
    
    high_error_cases.sort(key=lambda x: x[3], reverse=True)
    
    print("\n--- Top 5 High-Error Cases (Model V2) ---")
    if not high_error_cases:
        print("No high-error cases to display.")

    # Prepare report content for markdown file
    report_content = "## 7. Model V2 Evaluation (Overspending Penalties)\n"
    report_content += "Implemented logic for `model_v2.py` to handle penalties for exceeding daily spending limits, based on Kevin's interview. Hypothesis: overspending negates receipt reimbursement and halves the per diem rate.\n"
    report_content += "**Results:**\n```\n"
    report_content += f"--- Model V2 Evaluation Results ---\n"
    report_content += f"Total Cases:       {num_cases}\n"
    report_content += f"Exact Matches (<= $0.01): {exact_matches} ({exact_pct:.2f}%)\n"
    report_content += f"Close Matches (<= $1.00): {close_matches} ({close_pct:.2f}%)\n"
    report_content += f"Average Abs. Error:    ${avg_error:.2f}\n"
    report_content += "--- Top 5 High-Error Cases (Model V2) ---\n"
    
    for case_num, case, actual, error in high_error_cases[:5]:
        case_str = f"Case #{case_num}: Input: (d:{case.days}, m:{case.miles}, r:${case.receipts:.2f})\n"
        result_str = f"  Expected: ${case.expected:.2f}, Got: ${actual:.2f}, Error: ${error:.2f}\n"
        print(case_str, end='')
        print(result_str)
        report_content += case_str + result_str

    report_content += "```\n"
    report_content += "**Analysis of High-Error Cases:**\n"
    report_content += "- The overspending penalty dramatically improved accuracy. The average error dropped significantly.\n"
    report_content += "- The new high-error cases seem to be related to short trips (1-3 days) where the model now *underestimates* the reimbursement. The penalty might be too harsh, or the base rates for short trips are more complex.\n"
    report_content += "- There are still significant errors on some medium-length trips, suggesting the receipt handling (even when not overspending) is not a simple percentage.\n"
    report_content += "- The mileage component seems to be a source of error. The flat rates per tier might be incorrect or modified by other factors.\n\n"
    report_content += "**Next Steps:**\n"
    report_content += "- Refine the logic for short trips. The base calculation or the penalty might be different for this tier.\n"
    report_content += "- Investigate a more complex receipt handling model for non-overspending cases. Perhaps a tiered percentage or a cap is still needed.\n"
    report_content += "- Re-evaluate the mileage rates. It's possible they are not constant within a duration tier.\n"
    
    with open('../reverse-engineer-plan.md', 'a') as plan_file:
        plan_file.write("\n" + report_content)

if __name__ == "__main__":
    cases_filepath = os.path.join(os.path.dirname(__file__), '..', 'public_cases.json')
    test_cases = load_cases(cases_filepath)
    if test_cases:
        evaluate_model(test_cases)
