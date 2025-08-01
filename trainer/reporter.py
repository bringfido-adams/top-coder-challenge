# trainer/reporter.py
"""
Contains logic for generating reports for the training process.
This includes analyzing and reporting on hyperparameter tuning experiments
and clustering high-error cases from evaluation runs.
"""
import sys
import pandas as pd
import numpy as np
import textwrap
import json

def _analyze_parameter(param_name, df):
    """
    Analyzes a single parameter's impact on performance.
    For a given parameter, this function calculates its correlation with the
    performance score and identifies the top-performing values from the trials.
    :param str param_name: The name of the hyperparameter to analyze.
    :param pd.DataFrame df: The full DataFrame of all trial runs.
    :return: A markdown string with the analysis for the parameter.
    :rtype: str
    """
    param_df = df[df['param_name'] == param_name].copy()
    if param_df.empty:
        return f"### {param_name}\n\n- No data available for this parameter."
    # Ensure 'value' is numeric for correlation calculation
    param_df['value'] = pd.to_numeric(param_df['value'], errors='coerce')
    param_df.dropna(subset=['value'], inplace=True)
    # Filter out non-finite scores for robustness
    param_df = param_df[np.isfinite(param_df['score'])]
    
    if param_df.empty:
        return f"### {param_name}\n\n- No finite data available for analysis."
    
    # Calculate sensitivity (correlation between value and score)
    sensitivity_md = "N/A (not enough data for correlation)"
    if len(param_df['value'].unique()) > 1:
        try:
            sensitivity = param_df['value'].corr(param_df['score'])
            if pd.isna(sensitivity):
                sensitivity_md = "N/A (correlation could not be computed)"
            else:
                sensitivity_md = f"`{sensitivity:+.3f}`"
        except Exception as e:
            print(f"Warning: Could not calculate correlation for parameter '{param_name}'. Error: {e}", file=sys.stderr)
            sensitivity_md = "N/A (error during calculation)"
        
    # Find the top 5 best-performing values by score
    top_values = param_df.sort_values('score', ascending=False).drop_duplicates('value').head(5)
    
    # Format the output as a markdown string
    report_lines = [
        f"### {param_name}",
        f"- **Sensitivity (Correlation with Score)**: {sensitivity_md}"
    ]
    
    if not top_values.empty:
        report_lines.append("- **Top 5 Performing Values**:")
        for _, row in top_values.iterrows():
            line = (
                f"  - `value: {row['value']:.4f}` (Score: {row['score']:.0f}, "
                f"E: {row['exact_matches']}, C: {row['close_matches']}, AE: {row['avg_error']:.2f})"
            )
            report_lines.append(line)
    return "\n".join(report_lines)

def _analyze_parameter_sensitivity(df):
    """
    Analyzes how changes in each hyperparameter affect performance scores
    by comparing scores across value quartiles.
    :param pd.DataFrame df: DataFrame containing tuning results.
    :return: A markdown string with the analysis.
    :rtype: str
    """
    report_lines = ["### Parameter Sensitivity Analysis"]
    param_names = sorted(df['param_name'].unique())
    
    sensitivity_scores = {}
    for param_name in param_names:
        param_df = df[df['param_name'] == param_name].copy()
        
        param_df['value'] = pd.to_numeric(param_df['value'], errors='coerce')
        param_df.dropna(subset=['value'], inplace=True)
        
        if len(param_df['value'].unique()) < 4:
            continue
            
        try:
            param_df['quartile'] = pd.qcut(param_df['value'], 4, labels=False, duplicates='drop')
            quartile_scores = param_df.groupby('quartile')['score'].mean()
            if len(quartile_scores) < 2: continue
            sensitivity = quartile_scores.std()
            if not pd.isna(sensitivity):
                sensitivity_scores[param_name] = sensitivity
            
        except ValueError:
            continue
        except Exception as e:
            print(f"Warning: Could not analyze sensitivity for '{param_name}'. Error: {e}", file=sys.stderr)
            continue
            
    if not sensitivity_scores:
        report_lines.append("\n*Not enough distinct data points for sensitivity analysis.*")
        return "\n".join(report_lines)
        
    sorted_params = sorted(sensitivity_scores.items(), key=lambda item: item[1], reverse=True)
    
    report_lines.append("\nSensitivity is measured by the standard deviation of average scores across parameter value quartiles. Higher values indicate greater impact on performance.")
    
    for param_name, sensitivity in sorted_params:
        report_lines.append(f"- **{param_name}**: Sensitivity Score = `{sensitivity:.2f}`")
        
    return "\n".join(report_lines)

def _analyze_correlations(df):
    """
    Analyzes correlations between hyperparameters and performance metrics.
    :param pd.DataFrame df: DataFrame containing tuning results.
    :return: A markdown string with the analysis.
    :rtype: str
    """
    try:
        df['trial_key'] = df[['score', 'exact_matches', 'close_matches', 'avg_error']].apply(tuple, axis=1)
        
        params_wide_df = df.pivot_table(index='trial_key', columns='param_name', values='value', aggfunc='first')
        perf_df = df.drop_duplicates('trial_key').set_index('trial_key')[['score', 'exact_matches', 'close_matches', 'avg_error']]
        wide_df = params_wide_df.join(perf_df).reset_index(drop=True)
        for col in params_wide_df.columns:
            wide_df[col] = pd.to_numeric(wide_df[col], errors='coerce')
        
        wide_df.dropna(how='any', inplace=True)
        if len(wide_df) < 2:
            return "### Correlation Matrix\n\n*Not enough data to compute correlations.*"
        corr_matrix = wide_df.corr()
        perf_metrics = ['score', 'exact_matches', 'close_matches', 'avg_error']
        param_names = list(params_wide_df.columns)
        corr_subset = corr_matrix.loc[param_names, perf_metrics]
        
        report_lines = [
            "### Correlation Matrix",
            "This table shows the Pearson correlation coefficient between each hyperparameter and the key performance metrics."
        ]
        header = "| Hyperparameter | " + " | ".join(f"`{m}`" for m in perf_metrics) + " |"
        separator = "|---|" + "---|" * len(perf_metrics)
        report_lines.extend([header, separator])
        
        for param, row in corr_subset.iterrows():
            row_str = f"| **{param}** |" + "".join([f" `{row[metric]:+.3f}` |" for metric in perf_metrics])
            report_lines.append(row_str)
            
        return "\n".join(report_lines)
    except Exception as e:
        return f"### Correlation Matrix\n\n*Could not generate correlation matrix. Error: {e}*"
    finally:
        if 'trial_key' in df.columns:
            df.drop(columns=['trial_key'], inplace=True, errors='ignore')

def _summarize_best_performing_configs(df):
    """
    Summarizes the top 5 performing configurations from the tuning runs.
    :param pd.DataFrame df: DataFrame containing tuning results.
    :return: A markdown string with the summary.
    :rtype: str
    """
    try:
        perf_cols = ['score', 'exact_matches', 'close_matches', 'avg_error']
        df['trial_key'] = df[perf_cols].apply(tuple, axis=1)
        
        top_trials = df.sort_values('score', ascending=False).drop_duplicates('trial_key').head(5)
        
        if top_trials.empty:
            return "### Best Configurations Summary\n\n*Not enough data to summarize.*"
            
        report_lines = ["### Best Configurations Summary"]
        
        for i, (_, trial_row) in enumerate(top_trials.iterrows()):
            report_lines.append(f"\n**Configuration {i + 1} (Score: {trial_row['score']:.0f})**")
            report_lines.append(f"- **Performance**: Exact Matches: {trial_row['exact_matches']}, Close Matches: {trial_row['close_matches']}, Avg Error: ${trial_row['avg_error']:.2f}")
            
            params_df = df[df['trial_key'] == trial_row['trial_key']]
            params_dict = dict(zip(params_df['param_name'], params_df['value']))
            
            params_str_parts = []
            for k, v in sorted(params_dict.items()):
                if isinstance(v, (float, np.floating)):
                    params_str_parts.append(f"'{k}': {v:.4f}")
                else:
                    params_str_parts.append(f"'{k}': {v}")
            params_str = f"{{{', '.join(params_str_parts)}}}"
            report_lines.append(f"- **Parameters**: `{params_str}`")
            
        return "\n".join(report_lines)
    except Exception as e:
        return f"### Best Configurations Summary\n\n*Could not generate summary. Error: {e}*"
    finally:
        if 'trial_key' in df.columns:
            df.drop(columns=['trial_key'], inplace=True, errors='ignore')

def generate_tuning_report(tuning_data, output_filepath):
    """
    Analyzes raw tuning data and generates a detailed markdown report.
    This function serves as the main entry point for the reporting module.
    It constructs the complete markdown report, starting with a summary, then
    iterating through all tuned hyperparameters to analyze their impact.
    
    :param list tuning_data: A list of dictionaries, where each dictionary
                             represents one experiment run from the tuner.
    :param str output_filepath: The path to save the generated markdown report.
    """
    if not tuning_data:
        print("Warning: No tuning data provided to generate report.", file=sys.stderr)
        report_content = "# Hyperparameter Tuning Analysis Report\n\nNo tuning data was provided."
        try:
            with open(output_filepath, 'w') as f:
                f.write(report_content)
            print(f"Generated an empty report at: {output_filepath}", file=sys.stderr)
        except IOError as e:
            print(f"Error writing empty report to {output_filepath}: {e}", file=sys.stderr)
        return
    df = pd.DataFrame(tuning_data)
    
    if df.empty:
        report_content = "# Hyperparameter Tuning Analysis Report\n\nNo tuning data was provided as the dataframe was empty."
        try:
            with open(output_filepath, 'w') as f:
                f.write(report_content)
            print(f"Generated an empty report at: {output_filepath}", file=sys.stderr)
        except IOError as e:
            print(f"Error writing empty report to {output_filepath}: {e}", file=sys.stderr)
        return
        
    df['score'] = (df['exact_matches'] * 1000) + (df['close_matches'] * 10) - df['avg_error']
    report_intro = textwrap.dedent("""
    # Hyperparameter Tuning Analysis Report
    
    This report summarizes the results of the hyperparameter tuning process.
    It provides a detailed analysis of each parameter's sensitivity and
    identifies the best performing values found during the trials.
    """).strip()
    high_level_sections = [
        "## High-Level Analysis",
        _summarize_best_performing_configs(df),
        _analyze_parameter_sensitivity(df),
        _analyze_correlations(df)
    ]
    detailed_sections = [
        "## Detailed Parameter-by-Parameter Analysis",
        "This section breaks down the performance for each hyperparameter individually, showing its correlation with the performance score and listing the top values discovered."
    ]
    
    param_names = sorted(df['param_name'].unique())
    for param_name in param_names:
        detailed_sections.append(_analyze_parameter(param_name, df))
        
    report_content = (f"{report_intro}\n\n---\n" + 
                      "\n\n".join(high_level_sections) + "\n\n---\n" +
                      "\n\n".join(detailed_sections))
    
    try:
        with open(output_filepath, 'w') as f:
            f.write(report_content.strip())
        print(f"Successfully generated tuning report at: {output_filepath}", file=sys.stderr)
    except IOError as e:
        print(f"Error writing report to {output_filepath}: {e}", file=sys.stderr)

def generate_high_error_cluster_report(high_error_cases):
    """
    Analyzes high-error cases using rule-based clustering and generates a summary report.
    Groups cases by trip duration, mileage efficiency, and daily spending.
    :param list high_error_cases: A list of high-error case tuples.
                                  Format: (case_num, case_obj, actual_reimb, error_amount)
    :return: A formatted markdown string with the cluster analysis.
    :rtype: str
    """
    if not high_error_cases:
        return "\n--- High-Error Case Cluster Analysis ---\nNo high-error cases to analyze.\n"
    clusters = {}
    total_high_error_cases = len(high_error_cases)
    # Bucketing rules
    # Each case can fall into multiple buckets (one for each dimension)
    for _, case, _, error in high_error_cases:
        days = case.days
        if days == 0: continue
        miles_per_day = case.miles / days
        spending_per_day = case.receipts / days
        # Dimension 1: Trip Duration
        if days <= 3:
            key = "Short Trips (<=3 days)"
        elif 4 <= days <= 6:
            key = "Medium Trips (4-6 days)"
        else: # days >= 7
            key = "Long Trips (>=7 days)"
        
        if key not in clusters: clusters[key] = []
        clusters[key].append(error)
        # Dimension 2: Mileage Efficiency
        if miles_per_day < 100:
            key = "Low Mileage/Day (<100)"
        elif miles_per_day <= 250:
            key = "Medium Mileage/Day (100-250)"
        else: # > 250
            key = "High Mileage/Day (>250)"
        if key not in clusters: clusters[key] = []
        clusters[key].append(error)
        
        # Dimension 3: Spending
        if spending_per_day < 75:
            key = "Low Spending/Day (<$75)"
        elif spending_per_day <= 150:
            key = "Medium Spending/Day ($75-$150)"
        else: # > 150
            key = "High Spending/Day (>$150)"
        if key not in clusters: clusters[key] = []
        clusters[key].append(error)
    
    # Filter out clusters that are too small to be significant
    min_cluster_size = max(5, int(total_high_error_cases * 0.05))
    meaningful_clusters = {
        k: v for k, v in clusters.items() 
        if len(v) >= min_cluster_size
    }
    if not meaningful_clusters:
        return "\n--- High-Error Case Cluster Analysis ---\nNo significant patterns found in high-error cases.\n"
    report_lines = ["\n\n--- High-Error Case Cluster Analysis ---", "Common characteristics of failing test cases:"]
    
    # Sort clusters by the number of cases they contain, descending
    sorted_clusters = sorted(meaningful_clusters.items(), key=lambda item: len(item[1]), reverse=True)
    for cluster_name, errors in sorted_clusters:
        count = len(errors)
        percentage = (count / total_high_error_cases) * 100
        avg_cluster_error = sum(errors) / count
        
        report_lines.append(
            f"- **{cluster_name}**: Accounts for **{count} cases ({percentage:.1f}%)** of high errors, with an average error of **${avg_cluster_error:.2f}**."
        )
    return "\n".join(report_lines) + "\n"
        
if __name__ == '__main__':
    print("This script is intended to be used as a module from other scripts (e.g., tuner.py).", file=sys.stderr)
    print("To test, you would call generate_tuning_report() with sample data.", file=sys.stderr)

