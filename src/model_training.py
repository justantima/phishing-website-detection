
import argparse
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "processed_phishing_data.csv"
)

MODEL_DIR = PROJECT_ROOT / "models"


# --------------------------------------------------
# MODEL CREATION
# --------------------------------------------------

def create_model(model_choice):

    if model_choice == "logistic":

        return "Logistic Regression", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            ))
        ])

    elif model_choice == "random_forest":

        return "Random Forest", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("classifier", RandomForestClassifier(
                n_estimators=200,
                class_weight="balanced",
                random_state=42,
                n_jobs=-1
            ))
        ])

    elif model_choice == "extra_trees":

        return "Extra Trees", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("classifier", ExtraTreesClassifier(
                n_estimators=200,
                class_weight="balanced",
                random_state=42,
                n_jobs=-1
            ))
        ])


# --------------------------------------------------
# TRAIN AND EVALUATE ONE MODEL
# --------------------------------------------------

def train_model(model_choice):

    print("\n1. Loading processed dataset...")

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    df = pd.read_csv(DATA_PATH)

    metadata_columns = ["url", "hostname", "label"]

    feature_columns = [
        column for column in df.columns
        if column not in metadata_columns
    ]

    X = df[feature_columns]
    y = df["label"].astype(int)
    groups = df["hostname"]

    print("Dataset shape:", df.shape)
    print("Numerical features:", len(feature_columns))

    print("\n2. Splitting dataset by hostname...")

    splitter = GroupShuffleSplit(
        n_splits=1,
        test_size=0.20,
        random_state=42
    )

    train_indices, test_indices = next(
        splitter.split(X, y, groups=groups)
    )

    X_train = X.iloc[train_indices]
    X_test = X.iloc[test_indices]

    y_train = y.iloc[train_indices]
    y_test = y.iloc[test_indices]

    train_hosts = set(groups.iloc[train_indices])
    test_hosts = set(groups.iloc[test_indices])

    assert train_hosts.isdisjoint(test_hosts)

    print("Training rows:", len(X_train))
    print("Testing rows:", len(X_test))
    print("Shared hostnames:", len(train_hosts & test_hosts))

    print("\n3. Creating selected model...")

    model_name, model = create_model(model_choice)

    print("Selected model:", model_name)

    print("\n4. Training model...")
    print("Please wait. Training is in progress.")

    model.fit(X_train, y_train)

    print("\n5. Evaluating model...")

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test,
        predictions,
        pos_label=0,
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        pos_label=0,
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predictions,
        pos_label=0,
        zero_division=0
    )

    roc_auc = roc_auc_score(
    y_test,
    probabilities
)

    print("\n========== MODEL RESULTS ==========")

    print("Model:", model_name)
    print("Accuracy:", round(accuracy, 4))
    print("Phishing Precision:", round(precision, 4))
    print("Phishing Recall:", round(recall, 4))
    print("Phishing F1 Score:", round(f1, 4))
    print("Phishing ROC-AUC:", round(roc_auc, 4))

    print("\nClassification Report:")

    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1],
        target_names=["Phishing", "Legitimate"],
        zero_division=0
    ))

    print("Confusion Matrix:")

    print(confusion_matrix(
        y_test,
        predictions,
        labels=[0, 1]
    ))

    # Save this model separately

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    model_filename = f"{model_choice}_model.joblib"

    model_path = MODEL_DIR / model_filename

    model_artifact = {
        "model": model,
        "model_name": model_name,
        "feature_columns": feature_columns,
        "label_mapping": {
            0: "Phishing",
            1: "Legitimate"
        },
        "metrics": {
            "accuracy": accuracy,
            "phishing_precision": precision,
            "phishing_recall": recall,
            "phishing_f1": f1,
            "phishing_roc_auc": roc_auc
        }
    }

    joblib.dump(model_artifact, model_path)

    print("\n6. Model saved successfully!")
    print("Saved location:", model_path)


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Train one phishing detection model at a time."
    )

    parser.add_argument(
        "model",
        choices=["logistic", "random_forest", "extra_trees"],
        help="Choose which model to train."
    )

    args = parser.parse_args()

    train_model(args.model)
