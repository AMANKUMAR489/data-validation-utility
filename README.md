# Data Validation Utility

A rule-based data validation utility built in Python to detect missing and duplicate records in structured CSV datasets.

## Features
- Detects rows containing missing values
- Identifies duplicate records efficiently using set data structure
- Generates structured validation report

## Tech Stack
- Python
- CSV module
- Set data structure for duplicate detection

## How It Works
The script reads a CSV file, skips the header row, and iterates through each record:
- Checks for empty fields
- Converts each row to a tuple for hash-based duplicate detection
- Prints summary report

## Future Improvements
- Email format validation
- Numeric range validation
- Export validation report to file
- Logging system
