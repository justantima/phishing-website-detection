
import streamlit as st

from src.prediction import predict_url


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PhishGuard | Phishing Detection",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

    .stApp {
        background-color: #0b1220;
        color: #f1f5f9;
    }

    .block-container {
        max-width: 850px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .main-title {
        text-align: center;
        font-size: 44px;
        font-weight: 800;
        color: #60a5fa;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 16px;
        margin-bottom: 30px;
    }

    .info-box {
        background-color: #172338;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #334155;
        margin-bottom: 25px;
        line-height: 1.7;
    }

    .section-heading {
        color: #60a5fa;
        font-weight: 700;
    }

    div.stButton > button,
    div.stFormSubmitButton > button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: 600;
        padding: 10px;
    }

    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover {
        background-color: #1d4ed8;
        color: white;
    }

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🛡️ PhishGuard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Machine Learning Based Phishing Website Detection System'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="info-box">
    <b>Protect yourself from suspicious websites.</b><br><br>
    Enter a website URL below. PhishGuard analyzes its
    characteristics using a trained Extra Trees machine
    learning model and provides a phishing-risk prediction.
</div>
""", unsafe_allow_html=True)


# ==========================================
# 4. URL INPUT
# ==========================================

st.markdown("### 🔍 Website URL Scanner")

with st.form("url_analysis_form"):

    url = st.text_input(
        "Enter website URL",
        placeholder="https://example.com"
    )

    submitted = st.form_submit_button(
        "Analyze Website",
        use_container_width=True
    )


# ==========================================
# 5. URL ANALYSIS
# ==========================================

if submitted:

    if not url.strip():

        st.error("Please enter a website URL.")

        st.session_state.pop("analysis_result", None)

    else:

        try:

            with st.spinner("Analyzing website URL..."):

                result = predict_url(url)

            st.session_state["analysis_result"] = result

        except (ValueError, FileNotFoundError) as error:

            st.session_state.pop("analysis_result", None)

            st.error(str(error))

        except Exception:

            st.session_state.pop("analysis_result", None)

            st.error(
                "An unexpected error occurred during analysis. "
                "Please check the application setup."
            )


# ==========================================
# 6. DISPLAY PREDICTION
# ==========================================

if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]

    st.divider()

    st.markdown("## 📊 Analysis Results")

    st.write("**Analyzed URL:**")

    st.code(result["url"])

    if result["prediction"] == "Phishing":

        st.error(
            "🚨 PHISHING DETECTED\n\n"
            "The machine-learning model classified this URL "
            "as potentially phishing. Avoid interacting with "
            "the website unless it has been independently verified."
        )

    else:

        st.success(
            "✅ NO PHISHING INDICATORS DETECTED\n\n"
            "The model classified this URL as legitimate. "
            "This does not guarantee that the website is safe."
        )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Model Confidence",
            f"{result['confidence']:.2%}"
        )

    with col2:

        st.metric(
            "Features Analyzed",
            len(result["features"])
        )

    st.write("**Machine Learning Model:**", result["model"])

    with st.expander("View extracted URL features"):

        st.json(result["features"])


# ==========================================
# 7. HOW IT WORKS
# ==========================================

st.divider()

st.markdown("## ⚙️ How PhishGuard Works")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
    **1. URL Input**

    User enters a website URL.

    **2. Feature Extraction**

    The system extracts 18 numerical URL characteristics.
    """)

with col2:

    st.markdown("""
    **3. ML Analysis**

    Extra Trees analyzes the extracted features.

    **4. Prediction**

    The application displays the model's result.
    """)


# ==========================================
# 8. ABOUT THE PROJECT
# ==========================================

st.divider()

st.markdown("## 🛡️ About PhishGuard")

st.write("""
PhishGuard is a machine-learning-based phishing website
detection project.

It uses URL characteristics and a trained Extra Trees
classifier to identify URLs that resemble phishing URLs
in its training data.
""")

st.info("""
**Current detection scope:** This version analyzes URL
characteristics only. It does not visit websites, inspect
webpage content, or independently check live threat-intelligence
databases.
""")

st.warning("""
**Security reminder:** A legitimate prediction does not
guarantee that a website is safe. Never enter passwords,
banking information, or personal details into an untrusted
website.
""")


# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.caption(
    "PhishGuard | Machine Learning Cybersecurity Project | 2026"
)

st.caption(
    "Built with Python, Pandas, Scikit-learn and Streamlit."
)
