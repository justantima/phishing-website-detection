
import pandas as pd
from pathlib import Path

from src.feature_extraction import extract_features, parse_url


# Locate project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "PhiUSIIL_Phishing_URL_Dataset.csv"
)

OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "processed_phishing_data.csv"
)


def prepare_dataset():
    """Clean the dataset and extract URL-based features."""

    print("1. Loading original dataset...")

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(
        DATA_PATH,
        usecols=["URL", "label"]
    )

    original_rows = len(df)

    print("Original dataset:", df.shape)

    # Remove missing and empty URLs
    df = df.dropna(subset=["URL", "label"]).copy()

    df["URL"] = df["URL"].astype(str).str.strip()
    df = df[df["URL"] != ""]

    # Convert labels to numeric values
    df["label"] = pd.to_numeric(
        df["label"],
        errors="coerce"
    )

    df = df.dropna(subset=["label"])

    # Check that labels are valid
    if not set(df["label"].unique()).issubset({0, 1}):
        raise ValueError(
            "Unexpected labels found. Expected only 0 and 1."
        )

    df["label"] = df["label"].astype(int)

    # Remove duplicate URL-label pairs
    df = df.drop_duplicates(
        subset=["URL", "label"]
    ).reset_index(drop=True)

    print("2. Dataset after cleaning:", df.shape)

    print("3. Extracting URL features...")

    feature_rows = []
    valid_indices = []
    invalid_count = 0

    for index, url in enumerate(df["URL"]):

        try:
            features = extract_features(url)

            feature_rows.append(features)
            valid_indices.append(index)

        except (ValueError, TypeError, AttributeError):
            invalid_count += 1

        if (index + 1) % 25000 == 0:
            print(f"Processed {index + 1:,} URLs...")

    if not feature_rows:
        raise ValueError(
            "No valid URLs could be processed."
        )

    # Create the numerical feature dataset
    features_df = pd.DataFrame(feature_rows)

    # Preserve labels for successfully processed URLs
    valid_df = df.iloc[valid_indices].reset_index(drop=True)

    features_df["label"] = valid_df["label"].values

    # Preserve URL and hostname as metadata
    # These columns will not be used as model features
    features_df["url"] = valid_df["URL"].values

    features_df["hostname"] = features_df["url"].apply(
        lambda url: parse_url(url)[0]
    )

    # Check for missing values
    if features_df.isnull().any().any():
        raise ValueError(
            "Missing values found in processed dataset."
        )

    # Save the processed dataset
    print("4. Saving processed dataset...")

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    features_df.to_csv(
        OUTPUT_PATH,
        index=False
    )

    # Display preprocessing report
    print("\n========== PREPROCESSING REPORT ==========")

    print("Original rows:", original_rows)
    print("Processed rows:", len(features_df))
    print("Invalid URLs skipped:", invalid_count)

    print(
        "Number of numerical features:",
        len([
            column for column in features_df.columns
            if column not in ["label", "url", "hostname"]
        ])
    )

    print("\nLabel distribution:")
    print(
        features_df["label"].map({
            0: "Phishing",
            1: "Legitimate"
        }).value_counts()
    )

    print("\nFinal dataset shape:", features_df.shape)

    print("\nSaved successfully to:")
    print(OUTPUT_PATH)


if __name__ == "__main__":
    prepare_dataset()
