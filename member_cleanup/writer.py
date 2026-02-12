"""Output file writing module."""

import os


def save_cleaned_data(clean_df, garbage_df, output_dir='.'):
    """
    Write cleaned and quarantined records to separate CSV files.
    
    Outputs:
    - members_final.csv: Valid member records
    - quarantine.csv: Records flagged as invalid or test data
    
    Args:
        clean_df: DataFrame with validated records
        garbage_df: DataFrame with invalid records
        output_dir: Output directory (default: current directory)
    
    Returns:
        None
    """
    print("Writing output files...")
    
    if 'is_garbage' in clean_df.columns:
        clean_df = clean_df.drop(columns=['is_garbage'])
    
    clean_path = os.path.join(output_dir, 'members_final.csv')
    clean_df.to_csv(clean_path, index=False)
    print(f"Clean records: {clean_path}")
    
    garbage_path = os.path.join(output_dir, 'quarantine.csv')
    if 'is_garbage' in garbage_df.columns:
        garbage_df = garbage_df.drop(columns=['is_garbage'])
    garbage_df.to_csv(garbage_path, index=False)
    print(f"Quarantined records: {garbage_path}")
