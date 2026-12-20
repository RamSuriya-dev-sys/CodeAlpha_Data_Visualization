"""
Visualization module for the Retail Sales Data Visualization project.

This script loads the prepared dataset (`data/processed/cleaned_sales.csv`),
creates 10 publication-ready charts using Matplotlib and Seaborn, saves each
chart at 300 DPI inside `outputs/figures/`, and prints a data-backed summary
of the computed metrics.
"""

from pathlib import Path
import matplotlib

# Use a non-interactive backend so charts save cleanly in headless/script runs
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import seaborn as sns


# Resolve project paths relative to this script's location
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DATA_PATH = PROJECT_ROOT / "data" / "processed" / "cleaned_sales.csv"
FIGURES_DIR = PROJECT_ROOT / "outputs" / "figures"
OUTPUT_DPI = 300


def configure_visual_theme() -> None:
    """Apply a consistent, clean visual style across all Matplotlib/Seaborn charts."""
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.titlesize": 14,
            "axes.titleweight": "bold",
            "axes.titlepad": 14,
            "axes.labelsize": 11,
            "axes.labelweight": "bold",
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "legend.fontsize": 10,
            "legend.title_fontsize": 10,
        }
    )


def load_prepared_data(file_path: Path = PROCESSED_DATA_PATH) -> pd.DataFrame:
    """
    Load the cleaned sales dataset without modifying the source CSV file.

    Parameters
    ----------
    file_path : Path
        Path to `cleaned_sales.csv`.

    Returns
    -------
    pd.DataFrame
        Prepared DataFrame with `Date` parsed as datetime.
    """
    if not file_path.exists():
        raise FileNotFoundError(
            f"Prepared dataset not found at: {file_path}\n"
            "Run 'python src/data_preparation.py' first."
        )

    df = pd.read_csv(file_path, parse_dates=["Date"])
    if df.empty:
        raise ValueError(f"Prepared dataset at {file_path} is empty.")

    return df


def save_figure(fig: plt.Figure, output_dir: Path, filename: str) -> Path:
    """
    Save a Matplotlib figure as a 300 DPI PNG and close it to free memory.

    Parameters
    ----------
    fig : plt.Figure
        The figure to export.
    output_dir : Path
        Target directory for output figures.
    filename : str
        Output PNG filename.

    Returns
    -------
    Path
        Full path to the saved PNG file.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / filename
    fig.savefig(output_path, dpi=OUTPUT_DPI, bbox_inches="tight")
    plt.close(fig)
    return output_path


def plot_sales_by_product_line(df: pd.DataFrame, output_dir: Path) -> Path:
    """1. Vertical bar chart of total sales revenue grouped by product line."""
    grouped = (
        df.groupby("Product line")["Total"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(11, 6))
    colors = sns.color_palette("viridis", len(grouped))
    bars = ax.bar(
        grouped["Product line"],
        grouped["Total"],
        color=colors,
        edgecolor="black",
        linewidth=0.6,
    )

    ax.set_title("Total Sales Revenue by Product Line (Q1 2019)")
    ax.set_xlabel("Product Line")
    ax.set_ylabel("Total Sales Revenue ($)")
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.set_ylim(0, grouped["Total"].max() * 1.15)
    plt.xticks(rotation=20, ha="right")

    # Add exact dollar labels above each bar
    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"${height:,.2f}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
        )

    fig.tight_layout()
    return save_figure(fig, output_dir, "sales_by_product_line.png")


def plot_sales_by_city(df: pd.DataFrame, output_dir: Path) -> Path:
    """2. Bar chart comparing total sales revenue across cities."""
    grouped = (
        df.groupby("City")["Total"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    colors = sns.color_palette("Blues_d", len(grouped))
    bars = ax.bar(
        grouped["City"],
        grouped["Total"],
        color=colors,
        width=0.55,
        edgecolor="black",
        linewidth=0.6,
    )

    ax.set_title("Total Sales Revenue by City")
    ax.set_xlabel("City")
    ax.set_ylabel("Total Sales Revenue ($)")
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.set_ylim(0, grouped["Total"].max() * 1.15)

    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"${height:,.2f}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )

    fig.tight_layout()
    return save_figure(fig, output_dir, "sales_by_city.png")


def plot_monthly_sales_trend(df: pd.DataFrame, output_dir: Path) -> Path:
    """3. Line chart of monthly sales revenue sorted in chronological order."""
    monthly = (
        df.groupby(["Month", "Month_Name"])["Total"]
        .sum()
        .reset_index()
        .sort_values("Month")
    )

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.plot(
        monthly["Month_Name"],
        monthly["Total"],
        marker="o",
        markersize=9,
        linewidth=2.8,
        color="#1f77b4",
        label="Monthly Revenue",
    )

    ax.set_title("Monthly Sales Revenue Trend (Q1 2019)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Sales Revenue ($)")
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))

    y_min = monthly["Total"].min()
    y_max = monthly["Total"].max()
    padding = (y_max - y_min) * 0.35
    ax.set_ylim(max(0, y_min - padding), y_max + padding)

    # Label each month's exact revenue cleanly without touching the trend line
    for _, row in monthly.iterrows():
        is_valley = row["Total"] == y_min
        ax.annotate(
            f"${row['Total']:,.2f}",
            xy=(row["Month_Name"], row["Total"]),
            xytext=(0, -16 if is_valley else 10),
            textcoords="offset points",
            ha="center",
            va="top" if is_valley else "bottom",
            fontsize=10,
            fontweight="bold",
        )

    ax.legend(loc="lower right")
    fig.tight_layout()
    return save_figure(fig, output_dir, "monthly_sales_trend.png")


def plot_daily_sales_trend(df: pd.DataFrame, output_dir: Path) -> Path:
    """4. Line chart showing daily total sales across all dates in Q1 2019."""
    daily = df.groupby("Date")["Total"].sum().sort_index().reset_index()
    mean_daily = daily["Total"].mean()

    fig, ax = plt.subplots(figsize=(13, 5.5))
    ax.plot(
        daily["Date"],
        daily["Total"],
        color="#2b6cb0",
        linewidth=1.6,
        marker="o",
        markersize=3.8,
        label="Daily Total Sales",
    )
    ax.axhline(
        mean_daily,
        color="#dd6b20",
        linestyle="--",
        linewidth=2,
        label=f"Daily Average (${mean_daily:,.2f})",
    )

    ax.set_title("Daily Sales Revenue Trend (Jan 1 – Mar 30, 2019)")
    ax.set_xlabel("Date")
    ax.set_ylabel("Daily Revenue ($)")
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))

    # Format dates cleanly every 7 days so labels never collide
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=7))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    plt.xticks(rotation=30, ha="right")

    ax.legend(loc="upper right")
    fig.tight_layout()
    return save_figure(fig, output_dir, "daily_sales_trend.png")


def plot_payment_distribution(df: pd.DataFrame, output_dir: Path) -> Path:
    """5. Donut chart showing transaction count and percentage by payment method."""
    counts = df["Payment"].value_counts()
    total_tx = counts.sum()

    labels = [
        f"{method}\n{count:,} ({count / total_tx * 100:.1f}%)"
        for method, count in counts.items()
    ]
    colors = sns.color_palette("Set2", len(counts))

    fig, ax = plt.subplots(figsize=(8.5, 6))
    wedges, _ = ax.pie(
        counts.values,
        labels=labels,
        colors=colors,
        startangle=140,
        wedgeprops={"width": 0.42, "edgecolor": "white", "linewidth": 2},
        textprops={"fontsize": 10.5, "fontweight": "bold"},
        labeldistance=1.14,
    )

    # Add a clean summary label inside the donut center
    ax.text(
        0,
        0,
        f"Total\n{total_tx:,}\nTransactions",
        ha="center",
        va="center",
        fontsize=12,
        fontweight="bold",
        color="#2d3748",
    )

    ax.set_title("Payment Method Distribution", pad=18)
    ax.legend(
        wedges,
        counts.index.tolist(),
        title="Payment Method",
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
    )

    fig.tight_layout()
    return save_figure(fig, output_dir, "payment_distribution.png")


def plot_customer_type_distribution(df: pd.DataFrame, output_dir: Path) -> Path:
    """6. Count plot comparing Member vs. Normal customer transaction counts."""
    order = df["Customer type"].value_counts().index.tolist()
    total_tx = len(df)

    fig, ax = plt.subplots(figsize=(8, 5.5))
    sns.countplot(
        data=df,
        x="Customer type",
        order=order,
        hue="Customer type",
        legend=False,
        palette=["#3182ce", "#63b3ed"],
        edgecolor="black",
        linewidth=0.6,
        ax=ax,
    )

    ax.set_title("Customer Type Distribution (Member vs. Normal)")
    ax.set_xlabel("Customer Type")
    ax.set_ylabel("Number of Transactions")
    ax.set_ylim(0, df["Customer type"].value_counts().max() * 1.18)

    for patch in ax.patches:
        count = int(patch.get_height())
        pct = (count / total_tx) * 100
        ax.annotate(
            f"{count:,} ({pct:.1f}%)",
            xy=(patch.get_x() + patch.get_width() / 2, count),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=10.5,
            fontweight="bold",
        )

    fig.tight_layout()
    return save_figure(fig, output_dir, "customer_type_distribution.png")


def plot_gross_income_by_product_line(df: pd.DataFrame, output_dir: Path) -> Path:
    """7. Horizontal bar chart of gross income by product line (highest to lowest)."""
    grouped = (
        df.groupby("Product line")["gross income"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    colors = sns.color_palette("mako", len(grouped))
    bars = ax.barh(
        grouped["Product line"],
        grouped["gross income"],
        color=colors,
        edgecolor="black",
        linewidth=0.6,
    )

    # Put the highest gross-income category at the top of the chart
    ax.invert_yaxis()

    ax.set_title("Total Gross Income by Product Line (Highest to Lowest)")
    ax.set_xlabel("Total Gross Income ($)")
    ax.set_ylabel("Product Line")
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.set_xlim(0, grouped["gross income"].max() * 1.18)

    for bar in bars:
        width = bar.get_width()
        ax.annotate(
            f"${width:,.2f}",
            xy=(width, bar.get_y() + bar.get_height() / 2),
            xytext=(6, 0),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=10,
            fontweight="bold",
        )

    fig.tight_layout()
    return save_figure(fig, output_dir, "gross_income_by_product_line.png")


def plot_sales_distribution(df: pd.DataFrame, output_dir: Path) -> Path:
    """8. Histogram with KDE curve showing the distribution of invoice Total."""
    mean_val = df["Total"].mean()
    median_val = df["Total"].median()

    fig, ax = plt.subplots(figsize=(10, 5.5))
    sns.histplot(
        data=df,
        x="Total",
        bins=25,
        kde=True,
        color="#2b6cb0",
        edgecolor="white",
        alpha=0.75,
        ax=ax,
    )

    ax.axvline(
        mean_val,
        color="#e53e3e",
        linestyle="--",
        linewidth=2.2,
        label=f"Mean: ${mean_val:,.2f}",
    )
    ax.axvline(
        median_val,
        color="#1a202c",
        linestyle=":",
        linewidth=2.2,
        label=f"Median: ${median_val:,.2f}",
    )

    ax.set_title("Distribution of Transaction Sales Amounts (Total)")
    ax.set_xlabel("Transaction Total ($)")
    ax.set_ylabel("Number of Transactions")
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.legend(loc="upper right")

    fig.tight_layout()
    return save_figure(fig, output_dir, "sales_distribution.png")


def plot_sales_vs_gross_income(df: pd.DataFrame, output_dir: Path) -> Path:
    """9. Scatter plot comparing Total sales against gross income by product line."""
    fig, ax = plt.subplots(figsize=(10.5, 6))
    sns.scatterplot(
        data=df,
        x="Total",
        y="gross income",
        hue="Product line",
        palette="Set2",
        s=55,
        alpha=0.85,
        edgecolor="black",
        linewidth=0.4,
        ax=ax,
    )

    ax.set_title("Sales Revenue (Total) vs. Gross Income by Product Line")
    ax.set_xlabel("Total Sales Revenue ($)")
    ax.set_ylabel("Gross Income ($)")
    ax.xaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))

    # Note the exact fixed-margin linear relationship observed in the dataset
    ax.text(
        0.03,
        0.88,
        "Exact linear relationship:\nGross Income = 4.7619% of Total\n(5% tax applied over COGS)",
        transform=ax.transAxes,
        fontsize=9.5,
        bbox={"boxstyle": "round,pad=0.4", "facecolor": "#f7fafc", "edgecolor": "#cbd5e0"},
    )

    ax.legend(
        title="Product Line",
        loc="upper left",
        bbox_to_anchor=(1.02, 1),
        borderaxespad=0,
    )

    fig.tight_layout()
    return save_figure(fig, output_dir, "sales_vs_gross_income.png")


def plot_correlation_heatmap(df: pd.DataFrame, output_dir: Path) -> Path:
    """10. Correlation heatmap of non-constant numerical variables."""
    # Select numeric columns and automatically exclude constant columns (std == 0)
    numeric_df = df.select_dtypes(include=[np.number]).copy()
    non_constant_cols = [
        col for col in numeric_df.columns if numeric_df[col].nunique(dropna=True) > 1
    ]
    corr_matrix = numeric_df[non_constant_cols].corr()

    # Drop any row/column that is completely NaN just in case
    corr_matrix = corr_matrix.dropna(axis=0, how="all").dropna(axis=1, how="all")

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(
        corr_matrix,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        square=True,
        linewidths=0.6,
        cbar_kws={"label": "Pearson Correlation (r)"},
        ax=ax,
    )

    ax.set_title(
        "Correlation Heatmap of Numerical Features\n"
        "(Excludes constant 'gross margin percentage')"
    )
    plt.xticks(rotation=30, ha="right")
    plt.yticks(rotation=0)

    fig.tight_layout()
    return save_figure(fig, output_dir, "correlation_heatmap.png")


def generate_all_charts(
    data_path: Path = PROCESSED_DATA_PATH, output_dir: Path = FIGURES_DIR
) -> list[Path]:
    """
    Generate and save all 10 required visualization PNG files.

    Returns
    -------
    list of Path
        Paths to all saved PNG charts.
    """
    configure_visual_theme()
    df = load_prepared_data(data_path)

    chart_builders = [
        plot_sales_by_product_line,
        plot_sales_by_city,
        plot_monthly_sales_trend,
        plot_daily_sales_trend,
        plot_payment_distribution,
        plot_customer_type_distribution,
        plot_gross_income_by_product_line,
        plot_sales_distribution,
        plot_sales_vs_gross_income,
        plot_correlation_heatmap,
    ]

    saved_paths = []
    for builder in chart_builders:
        saved_path = builder(df, output_dir)
        saved_paths.append(saved_path)
        print(f"Saved: {saved_path}")

    return saved_paths


if __name__ == "__main__":
    paths = generate_all_charts()
    print(f"\nSuccessfully generated {len(paths)} charts in: {FIGURES_DIR}")
