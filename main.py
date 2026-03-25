from pathlib import Path

from src.data_loader import load_data
from src.nlp_analysis import (
    get_average_articles_per_day,
    get_category_distribution,
    get_daily_article_counts,
    get_most_active_source,
    get_top_keywords,
)
from src.text_cleaning import clean_text
from src.visualization import (
    plot_all_visualizations,
)


def main() -> None:
    data_path = Path(__file__).resolve().parent / "data" / "news.csv"
    df = load_data(data_path)
    if df is None:
        return

    df["Cleaned_Headline"] = df["Headline"].apply(clean_text)

    all_words = [
        w
        for tokens in df["Cleaned_Headline"]
        if isinstance(tokens, (list, tuple))
        for w in tokens
        if w
    ]

    category_dist = get_category_distribution(df)
    daily_counts = get_daily_article_counts(df)

    print(df[["Headline", "Cleaned_Headline"]].head())
    print(f"Total number of records: {len(df)}")

    top_keywords = get_top_keywords(df, "Cleaned_Headline", n=10)
    print("\nTop 10 keywords (word → count):")
    for rank, (word, count) in enumerate(top_keywords, start=1):
        print(f"  {rank:2}. {word:<20} {count}")

    print("\n" + "=" * 50)
    print("Category distribution (articles per category)")
    print("=" * 50)
    for category, count in category_dist.items():
        print(f"  {category:<18} {count}")

    print("\n" + "=" * 50)
    print("Most active source")
    print("=" * 50)
    print(f"  {get_most_active_source(df)}")

    print("\n" + "=" * 50)
    print("Daily article counts (first 10 days)")
    print("=" * 50)
    for day, count in daily_counts.head(10).items():
        day_str = day.strftime("%Y-%m-%d")
        print(f"  {day_str}  {count}")

    print("\n" + "=" * 50)
    print("Average articles per day")
    print("=" * 50)
    avg = get_average_articles_per_day(df)
    print(f"  {avg:.2f}")

    plot_all_visualizations(category_dist, daily_counts, all_words)


if __name__ == "__main__":
    main()
