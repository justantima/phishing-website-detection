
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "processed_phishing_data.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "reports" / "eda"


def perform_eda():

    print("Loading processed dataset...")

    df = pd.read_csv(DATA_PATH)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    # Convert labels into readable names for charts
    df["category"] = df["label"].map({
        0: "Phishing",
        1: "Legitimate"
    })

    print("\nDataset shape:", df.shape)

    print("\nStatistical summary:")
    print(df.describe().round(2))

    print("\nClass distribution:")
    print(df["category"].value_counts())

    # 1. Class distribution
    plt.figure(figsize=(8, 5))
    sns.countplot(
        data=df,
        x="category",
        hue="category",
        palette="Set2",
        legend=False
    )
    plt.title("Phishing vs Legitimate URL Distribution")
    plt.xlabel("URL Category")
    plt.ylabel("Number of URLs")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "class_distribution.png")
    plt.close()

    # 2. URL length distribution
    plt.figure(figsize=(9, 5))
    sns.histplot(
        data=df,
        x="url_length",
        hue="category",
        bins=50,
        kde=True,
        element="step"
    )
    plt.title("URL Length Distribution")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "url_length_distribution.png")
    plt.close()

    # 3. Hostname length comparison
    plt.figure(figsize=(8, 5))
    sns.boxplot(
        data=df,
        x="category",
        y="hostname_length",
        hue="category",
        palette="Set2",
        legend=False
    )
    plt.title("Hostname Length Comparison")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "hostname_length_comparison.png")
    plt.close()

    # 4. HTTPS usage comparison
    https_data = (
        df.groupby(["category", "uses_https"])
        .size()
        .reset_index(name="count")
    )

    plt.figure(figsize=(8, 5))
    sns.barplot(
        data=https_data,
        x="category",
        y="count",
        hue="uses_https"
    )
    plt.title("HTTPS Usage by URL Category")
    plt.xlabel("URL Category")
    plt.ylabel("Number of URLs")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "https_comparison.png")
    plt.close()

    # 5. Suspicious keyword comparison
    plt.figure(figsize=(8, 5))
    sns.boxplot(
        data=df,
        x="category",
        y="suspicious_keyword_count",
        hue="category",
        palette="Set2",
        legend=False
    )
    plt.title("Suspicious Keyword Count Comparison")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "keyword_comparison.png")
    plt.close()

    # 6. Feature correlation heatmap
    numeric_df = df.drop(columns=["category"])

    plt.figure(figsize=(15, 11))
    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0
    )
    plt.title("Feature Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "feature_correlation.png")
    plt.close()

    print("\nEDA completed successfully!")

    print("\nGraphs saved in:")
    print(OUTPUT_DIR)

    print("\nGenerated files:")
    for file in sorted(OUTPUT_DIR.glob("*.png")):
        print(file.name)


if __name__ == "__main__":
    perform_eda()
