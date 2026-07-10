import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

DATA_FILE = Path("data/udemy_courses.csv")
OUT_DIR = Path("output")
OUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


def load_and_clean():
    df = pd.read_csv(DATA_FILE)
    df = df.drop_duplicates(subset="course_title")
    df = df.dropna(subset=["price", "num_subscribers", "subject"])

    # price sometimes comes in as "Free" / non-numeric - coerce
    df["price"] = pd.to_numeric(df["price"], errors="coerce").fillna(0)

    df["published_timestamp"] = pd.to_datetime(df["published_timestamp"], errors="coerce")
    df["published_year"] = df["published_timestamp"].dt.year

    # completion/engagement proxy: reviews per subscriber
    df["review_ratio"] = df["num_reviews"] / df["num_subscribers"].replace(0, pd.NA)

    return df


def print_summary_stats(df):
    print("=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)
    print(f"\nTotal courses: {len(df):,}")
    print(f"\nPrice - mean: {df['price'].mean():.2f}, median: {df['price'].median():.2f}")
    print(f"\nSubscribers by subject (mean):")
    print(df.groupby("subject")["num_subscribers"].mean().round(0).sort_values(ascending=False))
    print(f"\nCorrelation matrix (price, subscribers, reviews, lectures, duration):")
    cols = ["price", "num_subscribers", "num_reviews", "num_lectures", "content_duration"]
    print(df[cols].corr().round(2))


def chart_subscribers_by_subject(df):
    plt.figure(figsize=(8, 5))
    order = df.groupby("subject")["num_subscribers"].mean().sort_values(ascending=False).index
    sns.barplot(data=df, x="subject", y="num_subscribers", order=order, estimator="mean", errorbar=None)
    plt.title("Average Subscribers by Subject")
    plt.ylabel("Avg Subscribers")
    plt.xlabel("")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "subscribers_by_subject.png", dpi=150)
    plt.close()


def chart_price_vs_subscribers(df):
    plt.figure(figsize=(7, 5))
    sns.scatterplot(data=df, x="price", y="num_subscribers", alpha=0.4, hue="subject")
    plt.title("Price vs. Subscribers")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "price_vs_subscribers.png", dpi=150)
    plt.close()


def chart_completion_proxy_by_level(df):
    plt.figure(figsize=(7, 5))
    order = df.groupby("level")["review_ratio"].mean().sort_values(ascending=False).index
    sns.barplot(data=df, x="level", y="review_ratio", order=order, errorbar=None)
    plt.title("Review Ratio (proxy for engagement) by Course Level")
    plt.ylabel("Reviews / Subscribers")
    plt.xlabel("")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "completion_proxy_by_level.png", dpi=150)
    plt.close()


def chart_courses_over_time(df):
    plt.figure(figsize=(7, 5))
    counts = df["published_year"].value_counts().sort_index()
    counts.plot(kind="line", marker="o")
    plt.title("Courses Published per Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Courses")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "courses_over_time.png", dpi=150)
    plt.close()


def chart_free_vs_paid(df):
    plt.figure(figsize=(6, 5))
    sns.boxplot(data=df, x="is_paid", y="num_subscribers", showfliers=False)
    plt.title("Subscribers: Free vs. Paid Courses")
    plt.xlabel("Is Paid")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "free_vs_paid.png", dpi=150)
    plt.close()


def main():
    df = load_and_clean()
    print_summary_stats(df)

    chart_subscribers_by_subject(df)
    chart_price_vs_subscribers(df)
    chart_completion_proxy_by_level(df)
    chart_courses_over_time(df)
    chart_free_vs_paid(df)

    print(f"\n5 charts written to {OUT_DIR}/")


if __name__ == "__main__":
    main()
