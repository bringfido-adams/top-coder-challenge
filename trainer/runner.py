import json
import sys
import os
import importlib
from collections import namedtuple
# Add the project root directory to the Python path to allow imports like trainer.models
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# A simple data structure for a test case, consistent with other eval scripts
TestCase = namedtuple('TestCase', ['days', 'miles', 'receipts', 'expected'])

def load_cases(filepath):
    """
    Loads test cases from the specified JSON file.
    Returns a list of TestCase namedtuples or None on error.
    """
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        cases = []
        for item in data:
            inp = item['input']
            # Ensure data types are correct, handling potential float strings
            cases.append(TestCase(
                days=int(float(inp['trip_duration_days'])),
                miles=int(float(inp['miles_traveled'])),
                receipts=float(inp['total_receipts_amount']),
                expected=float(item['expected_output'])
            ))
        return cases
    except FileNotFoundError:
        print(f"Error: Test case file not found at {filepath}", file=sys.stderr)
        return None
    except (json.JSONDecodeError, KeyError, ValueError) as e:
        print(f"Error parsing test cases from {filepath}: {e}", file=sys.stderr)
        return None

def load_model_module(model_name):
    """
    Dynamically imports a model module from the trainer.models directory.
    
    :param str model_name: The name of the model file (without .py).
    :return: The imported module object or None on error.
    """
    try:
        module_path = f"trainer.models.{model_name}"
        model_module = importlib.import_module(module_path)
        return model_module
    except ImportError as e:
        print(f"Error: Could not import model '{model_name}'. Check the name and path. Details: {e}", file=sys.stderr)
        return None

def run_evaluation(model_name, config, test_cases):
    """
    Runs the evaluation for a given model, configuration, and list of test cases.
    Returns a dictionary with performance metrics, not reports.
    :param str model_name: The name of the model to load.
    :param dict config: The configuration dictionary for the model's calculation function.
    :param list test_cases: A list of TestCase namedtuples.
    :return: A dictionary containing performance results, or None on failure.
    """
    model_module = load_model_module(model_name)
    if not model_module:
        return None
    try:
        calculate_reimbursement_func = getattr(model_module, 'calculate_reimbursement')
    except AttributeError:
        print(f"Error: Model '{model_name}' is missing 'calculate_reimbursement' function.", file=sys.stderr)
        return None
    if not test_cases:
        return {
            'model_name': model_name,
            'total_cases': 0, 'exact_matches': 0, 'close_matches': 0, 'avg_error': 0.0
        }
    num_cases = len(test_cases)
    exact_matches = 0
    close_matches = 0
    total_absolute_error = 0.0
    for case in test_cases:
        try:
            actual = calculate_reimbursement_func(case.days, case.miles, case.receipts, config)
            error = abs(actual - case.expected)
            
            total_absolute_error += error
            
            if error <= 0.01:
                exact_matches += 1
            
            if error <= 1.00:
                close_matches += 1
        except Exception as e:
            print(f"Error during calculation for model {model_name} with case {case}: {e}", file=sys.stderr)
    avg_error = total_absolute_error / num_cases if num_cases > 0 else 0
    return {
        'model_name': model_name,
        'total_cases': num_cases,
        'exact_matches': exact_matches,
        'close_matches': close_matches,
        'avg_error': avg_error,
    }

if __name__ == "__main__":
    # This block demonstrates how this runner can be used by another script (like a model tuner).
    print("--- Demonstrating trainer.runner usage ---", file=sys.stderr)
    
    model_to_test = 'v3_configurable'
    
    print(f"\nLoading model: '{model_to_test}'", file=sys.stderr)
    example_model_module = load_model_module(model_to_test)
    
    if example_model_module:
        try:
            default_config = getattr(example_model_module, 'get_config')()
            print("Successfully loaded default config.", file=sys.stderr)
            
            cases_path = os.path.join(os.path.dirname(__file__), '..', 'public_cases.json')
            print(f"Loading test cases from: {cases_path}", file=sys.stderr)
            cases = load_cases(cases_path)
            
            if cases:
                print(f"Loaded {len(cases)} test cases.", file=sys.stderr)
                results = run_evaluation(model_to_test, default_config, cases)
                
                if results:
                    print("\n--- Example Evaluation Results (Structured Data) ---", file=sys.stderr)
                    print(json.dumps(results, indent=2), file=sys.stderr)
                    
        except AttributeError:
            print(f"\nError: Model '{model_to_test}' is missing the required 'get_config' function.", file=sys.stderr)
        except Exception as e:
            print(f"\nAn unexpected error occurred during the example run: {e}", file=sys.stderr)
