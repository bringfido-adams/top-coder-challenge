# trainer/runner.py
import json
import os
import sys
import importlib
from collections import namedtuple

# Define a simple data structure for test cases.
Case = namedtuple('Case', ['days', 'miles', 'receipts', 'expected'])

def load_cases(filepath):
    """Loads test cases from a JSON file."""
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        # Ensure data is a list
        if not isinstance(data, list):
            print(f"Error: Expected a list of cases in {filepath}, but found {type(data)}.", file=sys.stderr)
            return []
            
        cases = []
        for i, item in enumerate(data):
            try:
                # Basic validation for required fields
                if not all(k in item for k in ['days', 'miles', 'receipts', 'expected']):
                     print(f"Warning: Skipping case #{i+1} in {filepath} due to missing keys.", file=sys.stderr)
                     continue
                case = Case(
                    days=int(float(item['days'])),
                    miles=int(float(item['miles'])),
                    receipts=float(item['receipts']),
                    expected=float(item['expected'])
                )
                cases.append(case)
            except (ValueError, TypeError) as e:
                print(f"Warning: Skipping case #{i+1} in {filepath} due to invalid data types: {e}", file=sys.stderr)
        
        return cases
    except FileNotFoundError:
        print(f"Error: Cases file not found at {filepath}", file=sys.stderr)
        return []
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from {filepath}", file=sys.stderr)
        return []

def load_model_module(model_name):
    """Dynamically loads a model module from the trainer.models package."""
    try:
        # The path to the model is relative to the 'trainer.models' package
        model_module_path = f'trainer.models.{model_name}'
        model_module = importlib.import_module(model_module_path)
        return model_module
    except ImportError:
        print(f"Error: Model '{model_name}' not found at '{model_module_path}.py'.", file=sys.stderr)
        return None

def filter_cases(cases, filter_str):
    """
    Filters a list of Case objects based on a Python expression.
    The case attributes ('days', 'miles', 'receipts', 'expected') are 
    available as variables in the expression.
    e.g., "days > 6 and miles < 500"
    """
    if not filter_str:
        return cases
    
    filtered_cases = []
    
    try:
        # Pre-compile the expression for efficiency.
        compiled_filter = compile(filter_str, '<string>', 'eval')
    except SyntaxError as e:
        print(f"Error: Invalid filter expression syntax: '{filter_str}'", file=sys.stderr)
        print(f"SyntaxError: {e}", file=sys.stderr)
        sys.exit(1)
        
    for case in cases:
        try:
            # Create a context for eval with case attributes.
            context = {
                "days": case.days,
                "miles": case.miles,
                "receipts": case.receipts,
                "expected": case.expected
            }
            # Evaluate the compiled expression in a restricted context.
            if eval(compiled_filter, {"__builtins__": {}}, context):
                filtered_cases.append(case)
        except Exception as e:
            # This catches errors like NameError if the filter uses an unknown variable.
            print(f"Warning: Error evaluating filter '{filter_str}' for case (d:{case.days}, m:{case.miles}, r:{case.receipts}).", file=sys.stderr)
            print(f"Error: {e}", file=sys.stderr)
            # A faulty filter should stop the process.
            sys.exit(1)
            
    return filtered_cases
