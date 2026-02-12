"""Data loading and parsing module."""

import pandas as pd


def load_data(filepath):
    """
    Load data from Excel or CSV file.
    
    Handles CSV files that may be mislabeled as .xls, including single-column
    CSVs where values are comma-separated. Uses heuristic matching to detect
    and map columns to expected fields: name, email, signup_date, plan, notes.
    
    Args:
        filepath: Path to the signup file (CSV or XLS/XLSX)
    
    Returns:
        DataFrame with loaded data, or None on failure
    """
    print("Loading data...")
    
    try:
       
        try:
            df = pd.read_csv(filepath, sep=None, engine='python')
        except Exception:
            df = pd.read_excel(filepath)

        
        if df.shape[1] == 1:
            first_col = df.columns[0]
            sample_vals = df[first_col].astype(str)
            if sample_vals.str.contains(',').any():
                print('Note: Detected comma-separated values — splitting columns')
                split_df = sample_vals.str.split(',', expand=True)

          
                first_row = split_df.iloc[0].astype(str).tolist()
                lower_first_row = [str(x).lower() for x in first_row]
                if ('name' in ','.join(lower_first_row)) and ('email' in ','.join(lower_first_row)):
                    split_df.columns = first_row
                    split_df = split_df.drop(index=0).reset_index(drop=True)
                else:
                    split_df.columns = [f'col_{i}' for i in range(split_df.shape[1])]

             
                df = _map_columns(split_df)

        print(f"Data loaded: {len(df)} rows")
        return df
    except Exception as e:
        print(f"Error loading file: {e}")
        return None


def _map_columns(split_df):
    """
    Map generic split columns to expected fields using content heuristics.
    
    Args:
        split_df: DataFrame with generic col_N column names
    
    Returns:
        DataFrame with mapped column names, or original if mapping fails
    """
    cols = split_df.columns.tolist()
    sample = split_df.fillna('').astype(str)

    email_col = None
    signup_col = None
    plan_col = None
    name_col = None

    
    for c in cols:
        col_vals = sample[c]
        if email_col is None and col_vals.str.contains('@').any():
            email_col = c
            continue
        if signup_col is None and col_vals.str.contains(r"\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4}", regex=True).any():
            signup_col = c
            continue
        if plan_col is None and col_vals.str.contains('plan', case=False).any():
            plan_col = c
            continue

  
    for c in cols:
        if c in (email_col, signup_col, plan_col):
            continue
        name_col = c
        break

   
    notes_cols = [c for c in cols if c not in (name_col, email_col, signup_col, plan_col)]

   
    mapped = pd.DataFrame()
    if name_col is not None:
        mapped['name'] = split_df[name_col].astype(str)
    if email_col is not None:
        mapped['email'] = split_df[email_col].astype(str)
    if signup_col is not None:
        mapped['signup_date'] = split_df[signup_col].astype(str)
    if plan_col is not None:
        mapped['plan'] = split_df[plan_col].astype(str)
    if notes_cols:
        notes_df = split_df[notes_cols]
        mapped['notes'] = notes_df.fillna('').astype(str).apply(
            lambda r: ' '.join([x for x in r.tolist() if x and x.lower() != 'nan']),
            axis=1
        )

   
    if set(['name', 'email']).issubset(mapped.columns):
        return mapped
    else:
        return split_df
