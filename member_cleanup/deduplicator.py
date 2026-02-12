"""Deduplication and multi-plan handling module."""


def handle_duplicates_and_multi_plan(df):
    """
    Deduplicate records by email, keeping the most recent signup.
    
    When multiple signups exist for the same email:
    - Set is_multi_plan = True to flag multi-plan activity
    - Retain only the most recent record by signup_date
    - Other records are dropped
    
    Args:
        df: DataFrame with clean data
    
    Returns:
        DataFrame with deduplicated records
    """
    print("Handling duplicates and multi-plan signups...")
    
    df = df.copy()
    df['is_multi_plan'] = False
    
   
    for email, group in df.groupby('email'):
        if len(group) > 1:
            df.loc[group.index, 'is_multi_plan'] = True
    
   
    df = df.sort_values(['email', 'signup_date'], ascending=[True, False])
    df = df.drop_duplicates(subset=['email'], keep='first')
    
    print(f"Deduplication complete: {len(df)} unique members")
    
    return df
