# Member Cleanup Script

## What It Does

Cleans messy signup data into two CSV files:

- **`members_final.csv`** - Clean data, ready for CRM
- **`quarantine.csv`** - Garbage/test data, for manual review

## Quick Start

```bash
# First time setup
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run the script
python member_cleanup.py
```

### 1. Change Garbage Keywords

Edit `member_cleanup/cleaner.py`:

```python
GARBAGE_KEYWORDS = [
    'test', 'admin', 'sample', 'demo', 'fake', 'junk',
    'dummy', 'temp', 'placeholder', 'xxx'
]
```

Example - only flag on 'test' and 'admin':

```python
GARBAGE_KEYWORDS = ['test', 'admin']
```

### 2. Change Input/Output Filenames

Edit `member_cleanup.py`:

```python
if __name__ == "__main__":
    input_file = "signup.xls"           # ← change input
    output_directory = "."              # ← change output folder
    main(input_file, output_directory)
```

Example:

```python
input_file = "data/members.xlsx"
output_directory = "output/"
```

## File Structure

```
oytra/
├── member_cleanup.py              ← RUN THIS FILE
├── member_cleanup/
│   ├── __init__.py
│   ├── loader.py                  Load & parse data
│   ├── cleaner.py                 Validate & standardize dates
│   ├── deduplicator.py            Remove duplicates, flag multi-plan
│   ├── writer.py                  Save CSV files
│   └── pipeline.py                Orchestrate all 5 stages
├── requirements.txt               pandas, openpyxl, xlrd
├── members_final.csv              (output - clean data)
├── quarantine.csv                 (output - garbage data)
└── README.md
```

---

## Output Files Explained

### members_final.csv

Import this to your CRM:

```
email,name,signup_date,plan,notes,is_multi_plan
john@gmail.com,John Doe,2023-01-15,Plan A,,False
alice@yahoo.com,Alice Brown,2023-02-07,Plan B,VIP,True
bob@hotmail.com,Bob Smith,2023-01-20,Plan A,,False
```

### quarantine.csv

Review these manually - they were flagged:

```
email,name,signup_date,plan,notes
test@test.com,Test User,2023-05-01,Plan A,IGNORE THIS
john.doe@gmail.com,Doe John,,2023-01-20,Plan B Phone signup
```


## Explanation: What Logic Did I Apply?

**Step 1 - Read the Data**
I read the Excel file. The data was jumbled, so I had to figure out what each column was. I looked for clues:

- Columns with "@" symbols = emails
- Columns with dates = signup dates
- Columns with "plan" = plans

**Step 2 - Fix Dates**
Dates came in different formats. Some were "01/15/23", some were "2023-01-15". I converted everything to "YYYY-MM-DD" so they match.

**Step 3 - Find Garbage**
I looked for obvious test records. If a name or email contained words like "test", "admin", "demo", or "fake" - I flagged it as garbage. I also flagged emails with no "@" symbol because they're broken.

**Step 4 - Remove Duplicates**
The same person signed up twice. Instead of keeping both, I kept only the latest one. But I added a flag saying "this person came back" so the sales team knows.

**Step 5 - Save Clean Results**
Two files:

- One file with good leads only
- One file with garbage leads for manual review

That's the whole logic. No magic.



## Why Did We Delete 20% of Leads? 

**What happened:**
Started with 8 records. Removed 3 that were garbage. Kept 5 good ones.

**Why we removed them:**

**1. Test Accounts**
Names like "Test User", "Admin", emails like "test@test.com". These are employees testing the form, not real customers. No point contacting them.

**2. Broken Emails**
Some emails were missing the "@" symbol. You can't email or contact someone with a broken email. They're typos or mistakes.

**3. Duplicates**
One person signed up twice through different landing pages. We kept only the latest one because:

- It shows their most recent interest
- Your CRM won't have fake duplicate records
- Your sales team doesn't call the same person twice

**The reality:**
5 clean leads are better than 8 leads with garbage. Your sales team won't waste time on fake records. Your CRM stays accurate.

Think of it this way: Would you rather have 100 phone numbers where 20 don't work, or 80 numbers you know are good?
