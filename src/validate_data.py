"""
Dataset validation script for the Retail Sales Data Visualization project.

This script loads the raw Supermarket Sales CSV file and inspects its
structure, data types, missing values, duplicate rows, and summary statistics
before any charts are created.
"""

from pathlib import Path
import pandas as pd


# Locate the project root folder (one level above src/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "supermarket_sales.csv"


def load_and_validate_dataset(csv_path: Path = DEFAULT_DATA_PATH) -> pd.DataFrame:
    """
    Load the raw CSV dataset and print a beginner-friendly validation report.

    Parameters
    ----------
    csv_path : Path
        Path to the raw supermarket sales CSV file.

    Returns
    -------
    pd.DataFrame
        The loaded DataFrame if validation succeeds.
    """
    # Check that the dataset file exists before attempting to read it
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Dataset not found at: {csv_path}\n"
            "Please place 'supermarket_sales.csv' inside 'data/raw/'."
        )

    # Read the CSV file into a Pandas DataFrame (a table of rows and columns)
    df = pd.read_csv(csv_path)

    if df.empty:
        raise ValueError(f"The dataset at {csv_path} is empty (0 rows).")

    print("=" * 60)
    print("DATASET VALIDATION REPORT")
    print("=" * 60)
    print(f"File Path: {csv_path}")

    # 1. Number of rows and columns
    rows, cols = df.shape
    print(f"\n1. Dataset Shape: {rows} rows x {cols} columns")

    # 2. Column names
    print("\n2. Column Names:")
    for index, col_name in enumerate(df.columns, start=1):
        print(f"   {index:2d}. {col_name}")

    # 3. Data types of each column
    print("\n3. Column Data Types:")
    print(df.dtypes.to_string())

    # 4. Missing values per column
    missing_counts = df.isnull().sum()
    print(f"\n4. Missing Values (Total = {int(missing_counts.sum())}):")
    print(missing_counts.to_string())

    # 5. Duplicate rows (and duplicate Invoice IDs if present)
    duplicate_rows = int(df.duplicated().sum())
    print(f"\n5. Duplicate Rows: {duplicate_rows}")
    if "Invoice ID" in df.columns:
        duplicate_invoices = int(df["Invoice ID"].duplicated().sum())
        print(f"   Duplicate Invoice IDs: {duplicate_invoices}")

    # 6. Basic statistical summary for numerical columns
    print("\n6. Basic Statistical Summary (Numerical Columns):")
    print(df.describe().round(4).to_string())

    # Also summarize categorical (text) columns for completeness
    print("\n7. Categorical Columns Summary:")
    print(df.describe(include=["object"]).to_string())
    print("=" * 60)

    return df


if __name__ == "__main__":
    load_and_validate_dataset()
