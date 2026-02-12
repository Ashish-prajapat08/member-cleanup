"""Data cleaning and validation module."""

import pandas as pd


GARBAGE_KEYWORDS = [
    'test', 'admin', 'sample', 'demo', 'fake', 'junk',
    'dummy', 'temp', 'placeholder', 'xxx'
]


def clean_dates(df):
    """
    Standardize all dates to YYYY-MM-DD format.
    
    Converts the signup_date column to datetime, then formats as ISO string.
    Invalid dates are coerced to NaT (which become NaN in string output).
    
    Args:
        df: DataFrame with signup_date column
    
    Returns:
        DataFrame with standardized dates
    """
    print("Standardizing dates...")
    
    df = df.copy()
    df['signup_date'] = pd.to_datetime(df['signup_date'], errors='coerce')
    df['signup_date'] = df['signup_date'].dt.strftime('%Y-%m-%d')
    
    return df


def flag_low_quality_leads(df):
    """
    Identify and separate garbage or test data.
    
    Records are flagged if they contain:
    - Common test keywords in name or email (test, admin, demo, fake, junk, etc.)
    - Invalid email format (no @ symbol)
    
    Args:
        df: DataFrame to filter
    
    Returns:
        Tuple of (clean_df, garbage_df)
    """
    print("Identifying low quality leads...")
    
    df = df.copy()
    df['is_garbage'] = False
    
    for idx, row in df.iterrows():
        email = str(row['email']).lower() if 'email' in row else ""
        name = str(row['name']).lower() if 'name' in row else ""
        
       
        for keyword in GARBAGE_KEYWORDS:
            if keyword in email or keyword in name:
                df.at[idx, 'is_garbage'] = True
                break
        
     
        if '@' not in email and email.strip() != "":
            df.at[idx, 'is_garbage'] = True
    
    clean_df = df[df['is_garbage'] == False].copy()
    garbage_df = df[df['is_garbage'] == True].copy()
    
    print(f"Found {len(garbage_df)} low quality records")
    print(f"{len(clean_df)} valid records remain")
    
    return clean_df, garbage_df
