# Virtual Column Adder

A Python function to compute and add a new virtual column to a pandas DataFrame based on mathematical string.

**Language:** Python3
**Libraries:** pandas, pytest

## Main features
* **Safe operations:** Uses `df.copy()` so the original data is never modified.
* **Validation:** Regex filters out invalid column names and unsupported operations.
* **Fast computing:** Uses built-in `pandas.eval()` for optimized calculations.
* **Error handling:** Returns an empty DataFrame instead of crashing on bad inputs or missing columns.

## How it works
1. Pass the DataFrame, a math rule, and the new column name.
2. The function validates the characters using Regex.
3. It evaluates the math expression using `eval()`.
4. Returns a brand new DataFrame with the added column (or an empty one if validation fails).

## Used technologies
* **Python:** Main language
* **Pandas:** Data manipulation & `.eval()`
* **re (Regex):** String validation
* **Pytest:** Unit testing