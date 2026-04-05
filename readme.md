# Student Grade Tracker

A Python-based command-line utility designed to handle the full lifecycle of student data: from parsing messy raw inputs to generating performance analytics.

## Features

### Task 1: Data Normalization

- **Cleaning**: Trims whitespace and normalizes names to Title Case using string manipulation.

- **Type Conversion**: Converts string-based roll numbers and comma-separated marks into integers and lists.

- **Validation**: Uses `isalpha()` checks to verify name integrity, marking entries with ✓ or ✗.

### Task 2: Subject Analysis & Input

- **Grading Logic**: Implements a standard A+ to F grading scale.

- **Statistical Summary**: Calculates totals, averages, and identifies extreme values (min/max).

- **Dynamic Entry**: Includes an interactive `while` loop to add subjects on the fly with robust error handling for invalid or out-of-range marks.

### Task 3: Class Analytics

- **Performance Reporting**: Generates a tabular report of student averages and Pass/Fail statuses (Threshold: 60%).

- **Aggregated Data**: Identifies the class topper and calculates the overall class mean.

### Task 4: Text Utility

- **NLP Basics**: Performs string stripping, case conversion, and pattern counting.

- **formatting**: Splits blocks of text into clean, numbered sentences with proper punctuation.

## How to Run
1. Ensure Python 3.x is installed.
2. Execute the script:
   ```bash
   python grade_tracker.py

For Task 2, the program will ask for input - you can add subjects and marks there.