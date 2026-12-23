import streamlit as st
import matplotlib.pyplot as plt

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from utils.resume_parser import extract_resume_text
from utils.skill_analyzer import extract_skills
from utils.score_calculator import calculate_skill_score


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #172554;
}

.subtitle {
    font-size: 16px;
    color: #64748b;
}

.metric-card {
    background-color: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    text-align: center;
}

.metric-title {
    color: #64748b;
    font-size: 14px;
}

.metric-value {
    color: #1d4ed8;
    font-size: 30px;
    font-weight: bold;
}

.section-title {
    color: #172554;
    font-size: 23px;
    font-weight: bold;
}

div.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("📄 AI Resume Analyzer")

    st.markdown("---")

    st.subheader("Navigation")

    st.write("🏠 Dashboard")
    st.write("📊 Resume Analysis")
    st.write("🎯 Skill Matching")
    st.write("📥 Download Report")

    st.markdown("---")

    st.info(
        "Upload your resume and compare it "
        "with a job description."
    )

    st.caption("Developed using Python and Machine Learning")


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze your resume, identify skills and measure job-description similarity.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- INPUT SECTION ----------------

st.markdown(
    '<div class="section-title">📂 Upload Your Resume</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    resume_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

with col2:
    st.write("**Supported File:** PDF")
    st.write("**Analysis:** Skills and Text Similarity")
    st.write("**Output:** Resume Match Report")


st.write("")

job_description = st.text_area(
    "📝 Paste Job Description",
    height=220,
    placeholder="Paste the job description here..."
)


# ---------------- ANALYSIS FUNCTION ----------------

if st.button("🚀 Analyze Resume", use_container_width=True):

    if resume_file is None:
        st.warning("Please upload your resume PDF.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            resume_text = extract_resume_text(resume_file)

            if not resume_text.strip():
                st.error(
                    "Could not extract text from this PDF. "
                    "Please upload a text-based PDF."
                )
                st.stop()

            # Extract skills
            found_skills = extract_skills(resume_text)
            required_skills = extract_skills(job_description)

            # Calculate skill score
            skill_score = calculate_skill_score(
                found_skills,
                required_skills
            )

            # Calculate text similarity
            vectorizer = TfidfVectorizer(
                stop_words="english"
            )

            tfidf_matrix = vectorizer.fit_transform(
                [resume_text, job_description]
            )

            similarity = cosine_similarity(
                tfidf_matrix[0:1],
                tfidf_matrix[1:2]
            )[0][0]

            nlp_score = round(similarity * 100, 2)

            # Final score
            final_score = round(
                (skill_score * 0.6) + (nlp_score * 0.4),
                2
            )

            missing_skills = [
                skill for skill in required_skills
                if skill not in found_skills
            ]

            # Store results
            st.session_state["analysis_done"] = True
            st.session_state["final_score"] = final_score
            st.session_state["skill_score"] = skill_score
            st.session_state["nlp_score"] = nlp_score
            st.session_state["found_skills"] = found_skills
            st.session_state["missing_skills"] = missing_skills

        except ValueError:
            st.error(
                "Text similarity could not be calculated. "
                "Please check your resume and job description."
            )

        except Exception as error:
            st.error(f"Something went wrong: {error}")


# ---------------- RESULTS SECTION ----------------

if st.session_state.get("analysis_done", False):

    final_score = st.session_state["final_score"]
    skill_score = st.session_state["skill_score"]
    nlp_score = st.session_state["nlp_score"]
    found_skills = st.session_state["found_skills"]
    missing_skills = st.session_state["missing_skills"]

    st.markdown("---")

    st.markdown(
        '<div class="section-title">📊 Resume Analysis Results</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # Metrics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">Overall Match Score</div>
                <div class="metric-value">{final_score}%</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">Skills Match</div>
                <div class="metric-value">{skill_score}%</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">Text Similarity</div>
                <div class="metric-value">{nlp_score}%</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    st.subheader("Overall Resume Match")

    st.progress(final_score / 100)

    if final_score >= 70:
        st.success("Good text and skill match with this job description.")

    elif final_score >= 40:
        st.warning("Moderate match. Some improvements may help.")

    else:
        st.info("Low match. Review the missing skills and job requirements.")

    # Skills
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("✅ Found Skills")

        if found_skills:
            for skill in found_skills:
                st.write(f"🟢 {skill}")
        else:
            st.write("No listed skills found.")

    with col2:
        st.subheader("❌ Missing Skills")

        if missing_skills:
            for skill in missing_skills:
                st.write(f"🔴 {skill}")
        else:
            st.write("No missing listed skills.")

    # Chart
    st.markdown("---")

    st.subheader("📈 Score Comparison")

    fig, ax = plt.subplots()

    labels = [
        "Overall Match",
        "Skills Match",
        "Text Similarity"
    ]

    values = [
        final_score,
        skill_score,
        nlp_score
    ]

    ax.bar(labels, values)
    ax.set_ylim(0, 100)
    ax.set_ylabel("Score (%)")
    ax.set_title("Resume Analysis")

    st.pyplot(fig)
    plt.close(fig)

    # Suggestions
    st.markdown("---")

    st.subheader("💡 Resume Improvement Suggestions")

    if missing_skills:
        st.write(
            "Consider learning or demonstrating these "
            "skills if they are relevant to your career goals:"
        )

        for skill in missing_skills:
            st.write(f"• {skill}")

    else:
        st.write(
            "All skills from the current skill list were detected. "
            "Keep your resume updated with accurate project details."
        )

    st.write(
        "• Add clear descriptions of your academic projects."
    )
    st.write(
        "• Mention relevant coursework and practical experience."
    )
    st.write(
        "• Check spelling, formatting and contact information."
    )

    # Download report
    st.markdown("---")

    st.subheader("📥 Download Analysis Report")

    report = f"""
AI RESUME ANALYZER REPORT
=========================

Overall Match Score: {final_score}%

Skills Match Score: {skill_score}%

Text Similarity Score: {nlp_score}%

Found Skills:
{', '.join(found_skills)}

Missing Skills:
{', '.join(missing_skills)}

Note:
These scores are based on a predefined skill list
and TF-IDF text similarity. They are not a hiring decision.
"""

    st.download_button(
        label="Download Report",
        data=report,
        file_name="Resume_Analysis_Report.txt",
        mime="text/plain"
    )


# ---------------- FOOTER ----------------

st.markdown("---")

st.caption(
    "AI Resume Analyzer | Built with Python, Streamlit, "
    "NLP and Scikit-learn"
)