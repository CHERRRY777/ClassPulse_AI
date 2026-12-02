
import streamlit as st
import os
import json

from processing.pipeline import process_classroom_video


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ClassPulse AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: #0B1120;
    color: #F8FAFC;
}

header[data-testid="stHeader"] {
    background: transparent;
}

section[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263247;
}

section[data-testid="stSidebar"] p {
    color: #CBD5E1;
}

.main .block-container {
    padding: 2rem 3rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #CBD5E1;
}

.hero {
    background: linear-gradient(120deg, #172554, #312E81, #1E1B4B);
    padding: 35px;
    border-radius: 18px;
    border: 1px solid #4338CA;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 36px;
    margin-bottom: 8px;
}

.hero p {
    font-size: 16px;
    color: #CBD5E1;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    margin-top: 30px;
    margin-bottom: 15px;
    color: #F8FAFC;
}

.metric-card {
    background: #172033;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #29364D;
    min-height: 125px;
}

.metric-label {
    color: #94A3B8;
    font-size: 14px;
}

.metric-value {
    color: #A78BFA;
    font-size: 30px;
    font-weight: 700;
    margin-top: 10px;
}

.info-card {
    background: #172033;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #29364D;
    margin-bottom: 15px;
}

.stButton > button {
    background: linear-gradient(90deg, #7C3AED, #4F46E5);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-weight: 600;
    width: 100%;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #6D28D9, #4338CA);
    border: none;
    color: white;
}

.stDownloadButton > button {
    background: #172033;
    color: #C4B5FD;
    border: 1px solid #7C3AED;
    border-radius: 10px;
    width: 100%;
}

div[data-testid="stFileUploader"] {
    background: #172033;
    padding: 20px;
    border-radius: 14px;
    border: 1px dashed #6366F1;
}

div[data-testid="stProgressBar"] > div > div {
    background: #8B5CF6;
}

div[data-testid="stMetric"] {
    background: #172033;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #29364D;
}

div[data-testid="stMetric"] label {
    color: #94A3B8;
}

div[data-testid="stMetricValue"] {
    color: #A78BFA;
}

hr {
    border-color: #29364D;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("# 🎓 ClassPulse AI")

    st.caption("INTELLIGENT CLASSROOM ANALYTICS")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Navigation",
        ["Dashboard", "New Evaluation", "About"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### System Status")

    st.markdown("🟢 **Application Ready**")

    st.caption("Powered by local AI models")

    st.divider()

    st.caption("ClassPulse AI © 2026")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page in ["Dashboard", "New Evaluation"]:

    st.markdown("""
    <div class="hero">
        <h1>Classroom Intelligence Platform</h1>
        <p>
            Analyze teaching quality, classroom communication,
            teaching materials and student interaction using AI.
        </p>
    </div>
    """, unsafe_allow_html=True)


    # --------------------------------------------------
    # VIDEO UPLOAD
    # --------------------------------------------------

    st.markdown(
        '<div class="section-title">📹 Upload Classroom Recording</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Upload your classroom recording to generate an AI-powered evaluation report."
    )

    uploaded_file = st.file_uploader(
        "Choose a classroom video",
        type=["mp4", "mov", "avi", "mkv"],
        help="Supported formats: MP4, MOV, AVI and MKV"
    )


    if uploaded_file is not None:

        st.success(f"Video selected: {uploaded_file.name}")

        st.video(uploaded_file)

        if st.button("🚀 Evaluate Classroom", type="primary"):

            os.makedirs("uploads", exist_ok=True)

            video_path = os.path.join(
                "uploads",
                uploaded_file.name
            )

            with open(video_path, "wb") as file:
                file.write(uploaded_file.getbuffer())

            try:

                with st.status(
                    "Analyzing classroom recording...",
                    expanded=True
                ) as status:

                    st.write("Extracting classroom audio...")
                    st.write("Extracting video frames...")
                    st.write("Analyzing classroom audio...")
                    st.write("Transcribing classroom speech...")
                    st.write("Analyzing classroom visuals...")
                    st.write("Evaluating teaching quality...")

                    result = process_classroom_video(video_path)

                    status.update(
                        label="Classroom evaluation completed!",
                        state="complete",
                        expanded=False
                    )

                st.session_state["evaluation_result"] = result

            except Exception as error:

                st.error(f"Evaluation failed: {error}")


    # --------------------------------------------------
    # DISPLAY RESULTS
    # --------------------------------------------------

    if "evaluation_result" in st.session_state:

        result = st.session_state["evaluation_result"]

        evaluation = result["evaluation"]

        st.divider()

        st.markdown(
            '<div class="section-title">📊 Evaluation Results</div>',
            unsafe_allow_html=True
        )

        overall_score = evaluation.get("overall_score")

        category = evaluation.get(
            "category",
            "Not available"
        )

        processing_time = result.get(
            "processing_time_seconds",
            "N/A"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            score_display = (
                f"{overall_score}/100"
                if overall_score is not None
                else "N/A"
            )

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">OVERALL QUALITY SCORE</div>
                <div class="metric-value">{score_display}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">CLASSROOM RATING</div>
                <div class="metric-value">{category}</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:

            time_display = (
                f"{processing_time} sec"
                if isinstance(processing_time, (int, float))
                else processing_time
            )

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">PROCESSING TIME</div>
                <div class="metric-value">{time_display}</div>
            </div>
            """, unsafe_allow_html=True)


        # --------------------------------------------------
        # DIMENSION SCORES
        # --------------------------------------------------

        st.markdown(
            '<div class="section-title">📈 Dimension Scores</div>',
            unsafe_allow_html=True
        )

        dimensions = evaluation.get("dimensions", {})

        dimension_items = list(dimensions.items())

        for start in range(0, len(dimension_items), 2):

            columns = st.columns(2)

            for index, (dimension, details) in enumerate(
                dimension_items[start:start + 2]
            ):

                score = details.get("score", 0)

                with columns[index]:

                    st.markdown(
                        f"**{dimension.replace('_', ' ').title()}**"
                    )

                    if score == 0:

                        st.info("Insufficient evidence")

                    else:

                        st.progress(score / 5)

                        st.caption(f"Score: {score}/5")


        # --------------------------------------------------
        # TEACHING OBSERVATIONS
        # --------------------------------------------------

        st.markdown(
            '<div class="section-title">🧠 AI Teaching Observations</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="info-card">',
            unsafe_allow_html=True
        )

        st.write(result.get("teaching_analysis", "No observations available."))

        st.markdown("</div>", unsafe_allow_html=True)


        # --------------------------------------------------
        # REASONS
        # --------------------------------------------------

        st.markdown(
            '<div class="section-title">📝 Reasons for Scores</div>',
            unsafe_allow_html=True
        )

        reasons = result.get("reasons", {})

        for dimension, reason in reasons.items():

            with st.expander(
                dimension.replace("_", " ").title()
            ):

                st.write(reason)


        # --------------------------------------------------
        # DOWNLOAD REPORT
        # --------------------------------------------------

        st.markdown(
            '<div class="section-title">📥 Download Report</div>',
            unsafe_allow_html=True
        )

        report = json.dumps(
            result,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            label="⬇ Download Evaluation Report (JSON)",
            data=report,
            file_name="classroom_evaluation.json",
            mime="application/json"
        )


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

elif page == "About":

    st.markdown("""
    <div class="hero">
        <h1>About ClassPulse AI</h1>
        <p>
            An AI-powered classroom quality evaluation platform.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### What ClassPulse AI evaluates")

    features = [
        ("🎯", "Teaching Clarity", "Evaluates explanation quality using available classroom evidence."),
        ("📚", "Class Structure", "Examines lesson organization and progression."),
        ("🎙️", "Audio Communication", "Analyzes classroom audio and communication."),
        ("🖥️", "Teaching Materials", "Examines visible learning materials."),
        ("👥", "Observable Interaction", "Identifies observable teacher-student interaction.")
    ]

    for icon, title, description in features:

        st.markdown(f"""
        <div class="info-card">
            <h3>{icon} {title}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)
