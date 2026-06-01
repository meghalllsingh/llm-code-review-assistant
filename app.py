import streamlit as st
from review_engine import review_code
from analyzer import analyze_python_code
from scoring import calculate_score
from report_generator import generate_report
from security_analyzer import security_scan
from language_detector import detect_language
from streamlit_ace import st_ace

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="AI Code Review Assistant",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>
.main {
    padding-top: 1rem;
}

h1, h2, h3 {
    text-align: center;
}

div[data-testid="metric-container"] {
    border: 1px solid #444;
    padding: 12px;
    border-radius: 12px;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
}

.hero {
    text-align: center;
    padding: 1.5rem;
    border-radius: 15px;
    background-color: #111;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.title("💻 AI Code Reviewer")

    st.markdown("---")

    st.write("### Features")
    st.write("✅ Language Detection")
    st.write("✅ Code Metrics")
    st.write("✅ Quality Scoring")
    st.write("✅ Security Scan")
    st.write("✅ AI Review")
    st.write("✅ Report Export")

    st.markdown("---")

    st.write("### Tech Stack")
    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Groq API")
    st.write("- Bandit")
    st.write("- AST Analysis")

# =========================
# BANNER (optional)
# =========================
# st.image("banner.png", use_container_width=True)

# =========================
# HERO SECTION
# =========================
st.markdown("""
<div class="hero">
<h1>💻 AI Code Review Assistant</h1>
<p>Analyze code quality, detect vulnerabilities, and get AI-powered suggestions.</p>
</div>
""", unsafe_allow_html=True)

# =========================
# INPUT SECTION
# =========================
uploaded_file = st.file_uploader(
    "Upload a code file",
    type=["py", "cpp", "java", "js"]
)

code = ""

if uploaded_file is not None:
    code = uploaded_file.read().decode("utf-8")
    st.success("File uploaded successfully!")

    st.subheader("Code Preview")
    st.code(code)

else:
    code = st_ace(
        placeholder="Paste your code here...",
        language="python",
        theme="monokai",
        height=300
    )

# =========================
# PROCESSING
# =========================
if code.strip():

    metrics = analyze_python_code(code)
    score_data = calculate_score(metrics)
    security_result = security_scan(code)
    language = detect_language(code)

    tab1, tab2, tab3 = st.tabs(
        ["📊 Analysis", "🔒 Security", "📝 AI Review"]
    )

    # =========================
    # TAB 1: ANALYSIS
    # =========================
    with tab1:

        st.subheader("🧠 Detected Language")
        st.info(language)

        st.subheader("📊 Code Metrics")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Lines", metrics["lines"])

        with col2:
            st.metric("Functions", metrics["functions"])

        with col3:
            st.metric("Classes", metrics["classes"])

        with col4:
            st.metric("Imports", metrics["imports"])

        st.subheader("⭐ Quality Assessment")

        col5, col6 = st.columns(2)

        with col5:
            st.metric("Quality Score", f"{score_data['quality_score']}/10")

        with col6:
            st.metric("Complexity", score_data["complexity"])

    # =========================
    # TAB 2: SECURITY
    # =========================
    with tab2:
        st.subheader("🔒 Security Scan Results")
        st.text_area("Bandit Output", security_result, height=300)

    # =========================
    # TAB 3: AI REVIEW
    # =========================
    with tab3:

        if st.button("Review Code"):

            with st.spinner("Analyzing with AI..."):
                review = review_code(code)

            st.subheader("📝 AI Review")
            st.markdown(review)

            report = generate_report(
                metrics,
                score_data,
                review
            )

            st.download_button(
                label="📥 Download Review Report",
                data=report,
                file_name="code_review_report.md",
                mime="text/markdown"
            )