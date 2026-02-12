"""Pipeline orchestration module."""

from .loader import load_data
from .cleaner import clean_dates, flag_low_quality_leads
from .deduplicator import handle_duplicates_and_multi_plan
from .writer import save_cleaned_data


def main(input_file, output_dir='.'):
    """
    Execute the full data cleanup pipeline.
    
    Pipeline stages:
    1. Load and parse signup data
    2. Standardize date formats
    3. Identify and quarantine invalid records
    4. Deduplicate by email, flagging multi-plan signups
    5. Write clean and quarantine files
    
    Args:
        input_file: Path to the signup file
        output_dir: Output directory for results
    
    Returns:
        None
    """
  
    print("Member Cleanup Pipeline")
  
    
   
    df = load_data(input_file)
    if df is None:
        print("Fatal: Could not load data. Exiting.")
        return
    
    print("\nInput data (first 5 rows):")
    print(df.head())
    
    
    df = clean_dates(df)
    
   
    clean_df, garbage_df = flag_low_quality_leads(df)
    
   
    clean_df = handle_duplicates_and_multi_plan(clean_df)
    
  
    save_cleaned_data(clean_df, garbage_df, output_dir)
    


    print("Cleanup Complete")

    print(f"\nResults:")
    print(f"  Original records:    {len(df)}")
    print(f"  Valid records:       {len(clean_df)}")
    print(f"  Quarantined records: {len(garbage_df)}")
    print(f"  Rejection rate:      {(len(garbage_df)/len(df)*100):.1f}%")
    print()
