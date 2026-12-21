
from pathlib import Path
import pandas as pd

# Find the project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dataset location
DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "PhiUSIIL_Phishing_URL_Dataset.csv"


def inspect_dataset():
    print("\n========== PHISHING DATASET INSPECTION ==========\n")

    # Check whether the dataset exists
    if not DATASET_PATH.exists():
        print("ERROR: Dataset file not found!")
        return

    # Load the dataset
    df = pd.read_csv(DATASET_PATH)

    # Display dataset information
    print("1. DATASET SHAPE")
    print("Rows and columns:", df.shape)

    print("\n2. FIRST FIVE RECORDS")
    print(df.head())

    print("\n3. COLUMN NAMES")
    print(df.columns.tolist())

    print("\n4. DATASET INFORMATION")
    df.info()

    print("\n5. MISSING VALUES")
    print(df.isnull().sum())

    print("\n6. DATA TYPES")
    print(df.dtypes)

    print("\n7. LABEL DISTRIBUTION")
    for column in df.columns:
        if column.lower() in ["label", "class", "result", "status"]:
            print(df[column].value_counts())
    
    print("\n========== INSPECTION COMPLETED ==========\n")


if __name__ == "__main__":
    inspect_dataset()
