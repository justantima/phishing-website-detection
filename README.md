# PhishGuard — Phishing Website Detection System
## 🚀 Live Demo

**Try PhishGuard online:**

[Open PhishGuard — Live Application](https://pj956indpz4ycpmgpogqxd.streamlit.app)

## 📸 Application Screenshots

### 1. PhishGuard Homepage
![PhishGuard Homepage](screenshots/homepage.png)

### 2. Legitimate Website Detection
![Legitimate Website Result](screenshots/legitimate_result.png)

### 3. Phishing Website Detection
![Phishing Website Result](screenshots/phishing_result.png)

PhishGuard is a machine-learning-based web application that analyzes website URLs and predicts whether they exhibit characteristics associated with phishing websites.

It uses an Extra Trees classification model trained on the PhiUSIIL phishing URL dataset and provides an interactive interface built with Streamlit.

## Features

- Detects potentially phishing URLs using machine learning.
- Extracts 18 numerical features from submitted URLs.
- Uses a trained Extra Trees classifier for prediction.
- Displays prediction results and model confidence.
- Validates URL input before analysis.
- Provides an interactive Streamlit dashboard.
- Includes exploratory data analysis and model training scripts.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data analysis |
| Joblib | Model serialization |
| Streamlit | Web application |

## Project Structure

```text
phishing-website-detection/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── extra_trees_model.joblib
│
├── notebooks/
│
├── reports/
│   └── eda/
│
├── src/
│   ├── __init__.py
│   ├── data_preprocessing.py
│   ├── feature_extraction.py
│   ├── inspect_dataset.py
│   ├── model_training.py
│   └── prediction.py
│
└── tests/
```

## How It Works

1. The user enters a website URL.
2. The application validates the submitted URL.
3. The feature extraction module calculates 18 numerical URL characteristics.
4. The trained Extra Trees model analyzes these features.
5. The application displays the predicted classification and model confidence.

## Machine Learning Model

PhishGuard uses an Extra Trees classifier trained on the PhiUSIIL Phishing URL Dataset.

Three classification algorithms were evaluated:

- Logistic Regression
- Random Forest
- Extra Trees

Extra Trees was selected for the initial application based on its phishing-class F1-score.

### Evaluation Results

| Metric | Extra Trees |
|---|---:|
| Accuracy | 99.59% |
| Phishing Precision | 99.83% |
| Phishing Recall | 99.22% |
| Phishing F1-score | 99.53% |
| ROC-AUC | 99.71% |

These results are from the project's held-out evaluation split. They should not be interpreted as guaranteed real-world detection performance.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd phishing-website-detection
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual repository URL.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Dataset

This project uses the PhiUSIIL Phishing URL Dataset for model development and evaluation.

The raw and processed datasets are not included in the GitHub repository. They must be obtained separately if you want to reproduce the complete training and preprocessing workflow.

## Important Limitations

PhishGuard currently analyzes URL characteristics only.

It does not currently:

- Visit or inspect website content.
- Verify domain registration or ownership.
- Query live phishing threat-intelligence databases.
- Guarantee that a website is safe or malicious.

A legitimate prediction does not guarantee website safety. Always exercise caution before entering personal information or payment details on unfamiliar websites.

## Future Improvements

- Integrate live phishing threat-intelligence services.
- Improve detection using domain and website-content analysis.
- Evaluate against newer and previously unseen phishing URLs.
- Expand automated testing.
- Improve model monitoring and update mechanisms.
