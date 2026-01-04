"""
plot_distribution.py

Examples:
  python plot_distribution.py

Requirements:
  pip install pandas seaborn matplotlib numpy

This script contains:
- plot_categorical_distribution(df, column, ...)
- plot_continuous_distribution(df, column, ...)
- A __main__ demo that generates sample data and shows both plots.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")


def plot_categorical_distribution(
    df,
    column,
    title=None,
    order=None,
    palette="pastel",
    annotate_pct=True,
    figsize=(8, 5),
    savepath=None,
):
    """
    Create a bar chart showing counts for each category in `column` of DataFrame `df`.

    Parameters:
    - df: pandas.DataFrame
    - column: str, column name in df (categorical)
    - title: str or None
    - order: list or None, order of categories (if None uses value_counts order)
    - palette: seaborn palette name or list of colors
    - annotate_pct: bool, annotate each bar with count and percentage
    - figsize: tuple
    - savepath: str or None, path to save the figure (e.g., 'gender_counts.png')

    Returns:
    - fig, ax
    """
    counts = df[column].value_counts(dropna=False)
    if order is None:
        order = counts.index.tolist()
    else:
        # ensure missing categories are included with count 0 if needed
        order = [o for o in order]

    fig, ax = plt.subplots(figsize=figsize)
    sns.barplot(x=counts.index, y=counts.values, order=order, palette=palette, ax=ax)

    ax.set_xlabel(column)
    ax.set_ylabel("Count")
    if title is None:
        ax.set_title(f"Distribution of {column}")
    else:
        ax.set_title(title)

    # Annotate counts and
