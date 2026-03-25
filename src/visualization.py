from __future__ import annotations

from collections.abc import Mapping, Sequence

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
import pandas as pd
from wordcloud import WordCloud


def _as_series(counts: pd.Series | Mapping[str, int]) -> pd.Series:
    return counts if isinstance(counts, pd.Series) else pd.Series(counts)


def plot_category_distribution(
    category_counts: pd.Series | Mapping[str, int],
    ax: Axes | None = None,
) -> None:
    """
    Bar chart of article counts per category.

    Args:
        category_counts: Category names mapped to counts (e.g. from
            :func:`src.nlp_analysis.get_category_distribution`).
    """
    s = _as_series(category_counts)

    fig: plt.Figure | None = None
    created_ax = False
    if ax is None:
        fig, ax = plt.subplots(figsize=(9, 5))
        created_ax = True

    ax.bar(
        s.index.astype(str),
        s.values,
        color="steelblue",
        edgecolor="black",
        linewidth=0.5,
    )
    ax.set_title("Articles per category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Article count")
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", fontsize=8)

    if created_ax and fig is not None:
        fig.tight_layout()
        plt.show()


def plot_category_pie(
    category_counts: pd.Series | Mapping[str, int],
    ax: Axes | None = None,
) -> None:
    """
    Pie chart of category share with percentage labels.

    Args:
        category_counts: Category names mapped to counts.
    """
    s = _as_series(category_counts)

    fig: plt.Figure | None = None
    created_ax = False
    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 8))
        created_ax = True

    ax.pie(
        s.values,
        labels=s.index.astype(str),
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"edgecolor": "white", "linewidth": 1},
        textprops={"fontsize": 8},
    )
    ax.set_title("Category share (pie)")
    ax.set_aspect("equal")

    if created_ax and fig is not None:
        fig.tight_layout()
        plt.show()


def plot_daily_trend(daily_counts: pd.Series, ax: Axes | None = None) -> None:
    """
    Line chart of articles published per day.

    Args:
        daily_counts: Series indexed by date (e.g. from
            :func:`src.nlp_analysis.get_daily_article_counts`), values are counts.
    """
    fig: plt.Figure | None = None
    created_ax = False
    if ax is None:
        fig, ax = plt.subplots(figsize=(10, 4))
        created_ax = True

    ax.plot(
        daily_counts.index,
        daily_counts.values,
        marker="o",
        linewidth=2,
        markersize=4,
        color="darkgreen",
    )
    ax.set_title("Daily article volume")
    ax.set_xlabel("Date")
    ax.set_ylabel("Articles")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right", fontsize=8)

    if created_ax and fig is not None:
        fig.tight_layout()
        plt.show()


def generate_wordcloud(word_list: Sequence[str], ax: Axes | None = None) -> None:
    """
    Build and display a word cloud from a sequence of words.

    Args:
        word_list: Tokens (e.g. flattened cleaned headlines).
    """
    text = " ".join(str(w) for w in word_list if w)
    fig: plt.Figure | None = None
    created_ax = False
    if ax is None:
        fig, ax = plt.subplots(figsize=(10, 5))
        created_ax = True

    if not text.strip():
        ax.text(
            0.5,
            0.5,
            "No words to display",
            ha="center",
            va="center",
            fontsize=14,
            transform=ax.transAxes,
        )
        ax.set_axis_off()
        ax.set_title("Word cloud")
    else:
        wc = WordCloud(
            width=900,
            height=450,
            background_color="white",
            colormap="viridis",
        ).generate(text)

        ax.imshow(wc, interpolation="bilinear")
        ax.set_axis_off()
        ax.set_title("Word cloud")

    if created_ax and fig is not None:
        fig.tight_layout()
        plt.show()


def plot_all_visualizations(
    category_counts: pd.Series | Mapping[str, int],
    daily_counts: pd.Series,
    word_list: Sequence[str],
) -> None:
    """
    Render all visualizations in a single 2x2 Matplotlib window.
    """
    fig, axs = plt.subplots(2, 2, figsize=(14, 10))
    axs = axs.ravel()

    plot_category_distribution(category_counts, ax=axs[0])
    plot_category_pie(category_counts, ax=axs[1])
    plot_daily_trend(daily_counts, ax=axs[2])
    generate_wordcloud(word_list, ax=axs[3])

    fig.subplots_adjust(wspace=0.25, hspace=0.35)
    fig.tight_layout()
    plt.show()
