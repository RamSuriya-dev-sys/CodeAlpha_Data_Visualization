"""
Data loading and preparation module for the Retail Sales Data Visualization project.

This script loads the raw Supermarket Sales CSV file without modifying it,
validates data quality (shape, data types, missing values, duplicates),
parses the Date column into datetime format, creates meaningful date-based
columns for visualization, and saves the prepared dataset to
`data/processed/cleaned_sales.csv`.
"""

from pathlib import Path
import pandas as pd


# Locate the project root folder (one level above src/)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "supermarket_sales.csv"
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed" / "cleaned_sales.csv"


def load_raw_data(file_path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    """
    Load the original raw CSV dataset without altering the source file.

    Parameters
    ----------
    file_path : Path
        Path to the raw CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded DataFrame.
    """
    if not file_path.exists():
        raise FileNotFoundError(
            f"Raw dataset not found at: {file_path}\n"
            "Make sure 'supermarket_sales.csv' exists in 'data/raw/'."
        )

    df = pd.read_csv(file_path)
    if df.empty:
        raise ValueError(f"The CSV file at {file_path} is empty.")

    return df


def inspect_dataset(df: pd.DataFrame, label: str = "Raw Dataset") -> dict:
    """
    Inspect dataset shape, columns, data types, missing values, and duplicates.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame to inspect.
    label : str
        Descriptive label printed in the summary header.

    Returns
    -------
    dict
        Summary metrics including row count, column count, missing count,
        and duplicate count.
    """
    rows, cols = df.shape
    missing_per_col = df.isnull().sum()
    total_missing = int(missing_per_col.sum())
    duplicate_rows = int(df.duplicated().sum())

    print(f"\n--- {label} Inspection ---")
    print(f"Shape: {rows} rows x {cols} columns")
    print(f"Missing Values: {total_missing}")
    print(f"Duplicate Rows: {duplicate_rows}")
    print("\nColumns and Data Types:")
    print(df.dtypes.to_string())

    return {
        "rows": rows,
        "columns": cols,
        "total_missing": total_missing,
        "duplicate_rows": duplicate_rows,
    }


def prepare_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean data types and extract meaningful date columns for visualization.

    Steps performed:
    1. Work on a copy so the raw DataFrame remains untouched.
    2. Strip leading/trailing whitespace from text columns.
    3. Convert 'Date' from text to Pandas datetime format.
    4. Extract meaningful calendar features:
       - Day (day of month, 1-31)
       - Month (numeric month, 1-12)
       - Month_Name (e.g., January, February, March)
       - Weekday (e.g., Monday, Tuesday, ...)
    5. Verify numeric columns use proper numeric data types.
    6. Keep all valid records (do not remove legitimate transactions).

    Parameters
    ----------
    df : pd.DataFrame
        Raw supermarket sales DataFrame.

    Returns
    -------
    pd.DataFrame
        Prepared DataFrame ready for data visualization.
    """
    # Always copy the DataFrame before making changes
    prepared_df = df.copy()

    # Clean extra spaces from text columns if any exist
    text_columns = prepared_df.select_dtypes(include=["object", "string"]).columns
    for col in text_columns:
        prepared_df[col] = prepared_df[col].astype(str).str.strip()

    # Convert 'Date' column (MM/DD/YYYY in raw CSV) into proper datetime format
    prepared_df["Date"] = pd.to_datetime(prepared_df["Date"], errors="coerce")

    # Verify that date parsing succeeded for every row
    failed_dates = int(prepared_df["Date"].isnull().sum())
    if failed_dates > 0:
        raise ValueError(f"Failed to parse {failed_dates} rows in the 'Date' column.")

    # Extract meaningful date features for monthly, daily, and weekday charts
    prepared_df["Day"] = prepared_df["Date"].dt.day
    prepared_df["Month"] = prepared_df["Date"].dt.month
    prepared_df["Month_Name"] = prepared_df["Date"].dt.month_name()
    prepared_df["Weekday"] = prepared_df["Date"].dt.day_name()

    # Ensure all numerical columns have appropriate numeric types
    numeric_columns = [
        "Unit price",
        "Quantity",
        "Tax 5%",
        "Total",
        "cogs",
        "gross margin percentage",
        "gross income",
        "Rating",
    ]
    for col in numeric_columns:
        if col in prepared_df.columns:
            prepared_df[col] = pd.to_numeric(prepared_df[col], errors="coerce")

    return prepared_df


def save_prepared_data(
    df: pd.DataFrame, output_path: Path = PROCESSED_DATA_PATH
) -> Path:
    """
    Save the prepared DataFrame to CSV, creating parent folders if needed.

    Parameters
    ----------
    df : pd.DataFrame
        Prepared DataFrame to save.
    output_path : Path
        Destination file path (`data/processed/cleaned_sales.csv`).

    Returns
    -------
    Path
        Path to the saved CSV file.
    """
    # Create data/processed/ directory automatically if it does not exist yet
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Save without the Pandas row index so the CSV stays clean
    df.to_csv(output_path, index=False)
    return output_path


def main() -> None:
    """Run the full data loading, inspection, preparation, and export pipeline."""
    # Step 1: Load raw CSV
    raw_df = load_raw_data(RAW_DATA_PATH)
    inspect_dataset(raw_df, label="Raw Dataset")

    # Step 2: Prepare data types and extract date columns
    cleaned_df = prepare_sales_data(raw_df)
    inspect_dataset(cleaned_df, label="Prepared Dataset")

    # Step 3: Save prepared CSV
    saved_file = save_prepared_data(cleaned_df, PROCESSED_DATA_PATH)
    print(f"\nPrepared dataset saved successfully to: {saved_file}")
    print(
        f"Date range covered: {cleaned_df['Date'].min().date()} "
        f"to {cleaned_df['Date'].max().date()}"
    )


if __name__ == "__main__":
    main()
