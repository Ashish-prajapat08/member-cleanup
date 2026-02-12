"""
Member Cleanup Script
Entry point for the member data cleanup pipeline.
Cleans messy member signup data and produces canonical member records.
"""

from member_cleanup import main


if __name__ == "__main__":
    input_file = "signup.xls"
    output_directory = "."
    main(input_file, output_directory)
