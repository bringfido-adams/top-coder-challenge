import json
import sys
import os
from collections import namedtuple

# Add the project root directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# Use the new baseline model for evaluation
from trainer.model_v1 import calculate_reimbursement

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

    print("--- Model V1 Evaluation Results ---")

    for i, case in enumerate(cases):
        actual = calculate_reimbursement(case.days, case.miles, case.receipts)
        error = abs(actual - case.expected)
        
        total_absolute_error += error
        
        if error <= 0.01:
            exact_matches += 1
        
        if error <= 1.00:
            close_matches += 1
            
        # Track cases with significant error for later analysis
        if error > 1.00:
            high_error_cases.append((i + 1, case, actual, error))

    avg_error = total_absolute_error / num_cases
    exact_pct = (exact_matches / num_cases) * 100
    close_pct = (close_matches / num_cases) * 100
    
    print(f"Total Cases:       {num_cases}")
    print(f"Exact Matches (<= $0.01): {exact_matches} ({exact_pct:.2f}%)")
    print(f"Close Matches (<= $1.00): {close_matches} ({close_pct:.2f}%)")
    print(f"Average Abs. Error:    ${avg_error:.2f}")
    
    # Sort high error cases by error descending and print the top 5
    high_error_cases.sort(key=lambda x: x[3], reverse=True)
    
    print("\n--- Top 5 High-Error Cases (Model V1) ---")
    if not high_error_cases:
        print("No high-error cases to display.")
    for case_num, case, actual, error in high_error_cases[:5]:
        print(f"Case #{case_num}: Input: (d:{case.days}, m:{case.miles}, r:${case.receipts:.2f})")
        print(f"  Expected: ${case.expected:.2f}, Got: ${actual:.2f}, Error: ${error:.2f}\n")

if __name__ == "__main__":
    # Assumes public_cases.json is in the parent directory relative to this script
    cases_filepath = os.path.join(os.path.dirname(__file__), '..', 'public_cases.json')
    test_cases = load_cases(cases_filepath)
    if test_cases:
        evaluate_model(test_cases)
