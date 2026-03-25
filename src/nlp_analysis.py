from __future__ import annotations

from collections import Counter

import pandas as pd


def get_top_keywords(
    df: pd.DataFrame,
    column: str,
    n: int = 10,
) -> list[tuple[str, int]]:
    """
    Rank the most frequent tokens across all rows in a token-list column.

    Args:
        df: Input dataframe.
        column: Name of the column whose values are lists (or tuples) of words.
        n: Number of top terms to return (by count).

    Returns:
        The n most common (word, count) pairs, descending by frequency.
    """
    words: list[str] = []
    for row in df[column]:
        if row is None or (isinstance(row, float) and pd.isna(row)):
            continue
        if isinstance(row, (list, tuple)):
            words.extend(str(w) for w in row if w)

    return Counter(words).most_common(n)


def get_category_distribution(df: pd.DataFrame) -> pd.Series:
    """
    Article counts grouped by news category.

    Expects a ``Category`` column.

    Returns:
        Series indexed by category with article counts (highest first).
    """
    return df["Category"].value_counts()


def get_most_active_source(df: pd.DataFrame) -> str:
    """
    The news source with the largest number of articles.

    Expects a ``Source`` column.

    Returns:
        Source name. If several tie for the maximum, the first by
        ``value_counts`` ordering is returned.
    """
    return df["Source"].value_counts().idxmax()


def get_daily_article_counts(df: pd.DataFrame) -> pd.Series:
    """
    Number of articles published on each calendar day.

    Expects a ``Published_Date`` column (parsed to datetime).

    Returns:
        Series indexed by normalized date (midnight timestamps), values are
        counts, sorted chronologically.
    """
    day = pd.to_datetime(df["Published_Date"]).dt.normalize()
    counts = day.value_counts().sort_index()
    counts.name = "article_count"
    return counts


def get_average_articles_per_day(df: pd.DataFrame) -> float:
    """
    Mean articles per day over days that appear in ``Published_Date``.

    Uses :func:`get_daily_article_counts` internally.
    """
    daily = get_daily_article_counts(df)
    return float(daily.mean())
