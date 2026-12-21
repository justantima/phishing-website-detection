
import ipaddress
import re
import joblib
import pandas as pd

from pathlib import Path
from urllib.parse import urlsplit

from src.feature_extraction import extract_features


# Locate the trained Extra Trees model
PROJECT_ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_ROOT / "models" / "extra_trees_model.joblib"


def load_model():
    """Load the trained machine-learning model."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Trained model not found: {MODEL_PATH}"
        )

    saved_data = joblib.load(MODEL_PATH)

    return saved_data


def validate_url(url):
    """Validate and normalize a website URL."""

    if not isinstance(url, str) or not url.strip():
        raise ValueError("Please enter a URL.")

    url = url.strip()

    # Add HTTPS if the user did not provide a scheme
    if "://" not in url:
        url = "https://" + url

    try:
        parsed = urlsplit(url)
        hostname = parsed.hostname

        # Check whether the port number is valid
        parsed.port

    except ValueError as error:
        raise ValueError("Invalid URL format.") from error

    # Only allow HTTP and HTTPS website addresses
    if parsed.scheme.lower() not in {"http", "https"}:
        raise ValueError("Only HTTP and HTTPS URLs are supported.")

    if not hostname:
        raise ValueError("Please enter a valid website address.")

    # Reject spaces in the hostname
    if any(character.isspace() for character in hostname):
        raise ValueError("The website address contains invalid spaces.")

    # Check whether the hostname is an IP address
    try:
        ipaddress.ip_address(hostname)

    except ValueError:

        # Validate an ordinary domain name
        if len(hostname) > 253:
            raise ValueError("The website address is too long.")

        if "." not in hostname:
            raise ValueError("Please enter a valid domain name.")

        labels = hostname.rstrip(".").split(".")

        for label in labels:

            if (
                not label
                or len(label) > 63
                or label.startswith("-")
                or label.endswith("-")
                or not re.fullmatch(r"[a-zA-Z0-9-]+", label)
            ):
                raise ValueError("Please enter a valid domain name.")

        # Validate the final domain extension
        if not re.fullmatch(r"[a-zA-Z]{2,63}", labels[-1]):
            raise ValueError("Please enter a valid domain extension.")

    return url


def predict_url(url):
    """Analyze a URL and return its phishing prediction."""

    # Step 1: Validate URL
    url = validate_url(url)

    # Step 2: Extract numerical features
    features = extract_features(url)

    # Step 3: Load trained model
    saved_data = load_model()

    model = saved_data["model"]
    feature_columns = saved_data["feature_columns"]

    # Step 4: Arrange features in training order
    input_data = pd.DataFrame(
        [features],
        columns=feature_columns
    )

    # Step 5: Make prediction
    prediction = int(model.predict(input_data)[0])

    # Step 6: Get prediction probability
    probabilities = model.predict_proba(input_data)[0]

    classes = list(model.classes_)

    confidence = float(
        probabilities[classes.index(prediction)]
    )

    # Step 7: Convert numerical label into readable result
    label_mapping = saved_data["label_mapping"]

    result = label_mapping[prediction]

    return {
        "url": url,
        "prediction": result,
        "label": prediction,
        "confidence": confidence,
        "model": saved_data["model_name"],
        "features": features,
    }
