import json
import pandas as pd
import numpy as np

def analyze_cases(filepath='public_cases.json'):
    """
    Loads and analyzes the public cases to uncover patterns.
    """
    with open(filepath, 'r') as f:
        data = json.load(f)

    # Flatten the data for easier DataFrame creation
    records = []
    for case in data:
        record = case['input']
        record['expected_output'] = case['expected_output']
        records.append(record)

    df = pd.DataFrame(records)

    # Avoid division by zero for trip_duration_days
    # Per interview with Kevin, trip duration seems to be a key divisor
    df['trip_duration_days_safe'] = df['trip_duration_days'].replace(0, 1)

    # Calculate derived features as per hypotheses in reverse-engineer-plan.md
    df['miles_per_day'] = df['miles_traveled'] / df['trip_duration_days_safe']
    df['spending_per_day'] = df['total_receipts_amount'] / df['trip_duration_days_safe']
    
    # Avoid division by zero for expected_output
    df['receipts_as_pct_of_reimbursement'] = df['total_receipts_amount'] / df['expected_output'].replace(0, np.nan)
    
    # Handle potential infinite values from division by zero and fill NaNs
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.fillna(0, inplace=True)


    print("--- Dataframe Head ---")
    print(df.head())
    print("\n--- Basic Statistics ---")
    print(df.describe())
    print("\n--- Correlation Matrix ---")
    # Select only numeric columns for correlation
    numeric_df = df.select_dtypes(include=np.number)
    print(numeric_df.corr())

if __name__ == "__main__":
    # Assuming the script is run from the root directory, like: python trainer/analyzer.py
    analyze_cases('public_cases.json')

