
import streamlit as st
from pypdf import PdfReader
import re
import os
from dotenv import load_dotenv
from google import genai

# Page configuration
st.set_page_config(
    page_title="ResumeAI | Intelligent Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Load CSS
with open("style.css", encoding="utf-8") as css:
    st.html(f"<style>{css.read()}</style>")

# Gemini API configuration
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key) if api_key else None

# Technical skills list
skills = [
    "Python", "Java", "C++", "C#",
    "HTML", "CSS", "JavaScript",
    "React", "Flutter", "Dart",
    "SQL", "MySQL", "Firebase",
    "Git", "GitHub", "Docker",
    "Machine Learning", "Data Analysis",
    "Software Testing", "REST API",
    "Excel", "Power BI", "AWS"
]

# Website header
st.html("""
    <div class="hero-section">
        <p class="brand-name">ResumeAI</p>

        <h1 class="hero-title">
            Your next career starts here.
        </h1>

        <p class="hero-description">
            Analyze your resume, discover skill gaps and get
            personalized AI-powered career recommendations.
        </p>
    </div>
""")

# Resume and job description columns
col1, col2 = st.columns(2, gap="large")

text = ""

# Resume upload section
with col1:
    with st.container(border=True, height=340):

        st.subheader("📄 Upload Resume")

        st.caption("Upload your CV in PDF format.")

        resume = st.file_uploader(
            "Upload your CV",
            type=["pdf"],
            label_visibility="collapsed"
        )

        if resume is not None:

            try:
                reader = PdfReader(resume)

                for page in reader.pages:
                    text += (
                        page.extract_text(
                            extraction_mode="layout"
                        ) or ""
                    ) + "\n"

                if text.strip():

                    st.success("Resume uploaded successfully!")

                    with st.expander("View extracted resume text"):

                        st.text_area(
                            "Resume Content",
                            value=text,
                            height=250,
                            disabled=True
                        )

                else:
                    st.warning("No readable text found in this PDF.")

            except Exception:
                text = ""
                st.error("Unable to read this PDF.")

# Job description section
with col2:
    with st.container(border=True, height=340):

        st.subheader("💼 Job Description")

        st.caption("Enter the requirements of your target job.")

        job_description = st.text_area(
            "Enter Job Description",
            height=200,
            placeholder="Paste the job description here...",
            label_visibility="collapsed"
        )

# Analyze button
left, center, right = st.columns([2, 1.2, 2])

if center.button(
    "✨ Analyze My Resume",
    type="primary",
    use_container_width=True
):

    # Input validation
    if resume is None:
        st.warning("Please upload your CV.")

    elif not text.strip():
        st.warning("Please upload a PDF containing readable text.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        # Extract resume skills
        resume_skills = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, text, re.IGNORECASE):
                resume_skills.append(skill)

        # Extract job skills
        job_skills = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, job_description, re.IGNORECASE):
                job_skills.append(skill)

        # Convert lists into sets
        resume_set = set(resume_skills)
        job_set = set(job_skills)

        # Compare skills
        matching_skills = resume_set & job_set
        missing_skills = job_set - resume_set

        # Analysis dashboard
        st.divider()

        st.header("Resume Analysis")

        st.caption(
            "Discover your strengths and areas for improvement."
        )

        if job_set:

            match_percentage = (
                len(matching_skills) / len(job_set)
            ) * 100

            result1, result2, result3 = st.columns(3)

            # Skill match card
            with result1:

                st.html(f"""
                    <div class="stat-card">

                        <div class="stat-label">
                            Skill Match
                        </div>

                        <div class="score-ring"
                            style="background: conic-gradient(
                                #5145CD {match_percentage}%,
                                #E2E8F0 0
                            );">

                            <div class="score-inner">
                                {match_percentage:.1f}%
                            </div>

                        </div>

                        <div class="stat-description">
                            {len(matching_skills)} of {len(job_set)}
                            recognized skills
                        </div>

                    </div>
                """)

            # Matching skills card
            with result2:

                st.html(f"""
                    <div class="stat-card">

                        <div class="stat-label">
                            Matching Skills
                        </div>

                        <div class="stat-number matching-number">
                            {len(matching_skills)}
                        </div>

                        <div class="stat-description">
                            Skills aligned with job requirements
                        </div>

                    </div>
                """)

            # Missing skills card
            with result3:

                st.html(f"""
                    <div class="stat-card">

                        <div class="stat-label">
                            Missing Skills
                        </div>

                        <div class="stat-number missing-number">
                            {len(missing_skills)}
                        </div>

                        <div class="stat-description">
                            Job skills not detected in your CV
                        </div>

                    </div>
                """)

            st.caption(
                "This percentage measures recognized skill coverage, "
                "not an ATS score or hiring probability."
            )

        else:
            st.warning(
                "No recognized skills found in the job description."
            )

        # Matching and missing skills sections
        skill_col1, skill_col2 = st.columns(2)

        with skill_col1:

            with st.container(border=True, height=200):

                st.subheader("Matching Skills")

                st.caption(
                    "Skills that align with the job requirements."
                )

                if matching_skills:

                    tags = "".join(
                        f'<span class="skill-tag matching-tag">{skill}</span>'
                        for skill in sorted(matching_skills)
                    )

                    st.html(tags)

                else:
                    st.info("No matching skills detected.")

        with skill_col2:

            with st.container(border=True, height=200):

                st.subheader("Missing Skills")

                st.caption(
                    "Skills not detected in your resume."
                )

                if missing_skills:

                    tags = "".join(
                        f'<span class="skill-tag missing-tag">{skill}</span>'
                        for skill in sorted(missing_skills)
                    )

                    st.html(tags)

                elif job_set:
                    st.success("All recognized job skills are present!")

                else:
                    st.info("No recognized job skills to compare.")

        # Display all detected skills
        with st.expander("View all detected skills"):

            st.markdown("**Detected Resume Skills**")

            resume_tags = "".join(
                f'<span class="skill-tag resume-tag">{skill}</span>'
                for skill in resume_skills
            )

            st.html(resume_tags or "No skills detected.")

            st.markdown("**Required Job Skills**")

            job_tags = "".join(
                f'<span class="skill-tag job-tag">{skill}</span>'
                for skill in job_skills
            )

            st.html(job_tags or "No skills detected.")

        # AI recommendations
        st.divider()

        with st.container(border=True):

            st.subheader("✨ AI Career Recommendations")

            st.caption(
                "Personalized skill-based insights powered by Gemini AI."
            )

            if client is None:

                st.warning("Gemini API key is missing.")

            elif not job_set:

                st.info(
                    "Enter a job description containing recognizable "
                    "technical skills to receive AI recommendations."
                )

            else:

                prompt = f"""
                Act as a professional career advisor.

                Resume skills: {resume_skills}

                Required job skills: {job_skills}

                Matching skills: {sorted(matching_skills)}

                Missing skills: {sorted(missing_skills)}

                Skill match percentage: {match_percentage:.1f}%

                Provide:

                1. Resume improvement suggestions.
                2. Skills the candidate should learn.
                3. Relevant project recommendations.
                4. Advice for improving job suitability.

                Use clear headings and short bullet points.

                Do not invent qualifications or experience.

                Base your advice only on the provided skills.

                Keep the recommendations clear and practical.
                """

                try:

                    with st.spinner("AI is analyzing your skills..."):

                        response = client.models.generate_content(
                            model="gemini-3.1-flash-lite",
                            contents=prompt
                        )

                        st.markdown(
                            response.text or
                            "No recommendations returned."
                        )

                except Exception as e:

                    error_message = str(e)
                    error_code = getattr(e, "code", None)

                    if error_code == 503:

                        st.warning(
                            "Gemini is currently experiencing high demand. "
                            "Please try again later."
                        )

                    elif error_code == 429:

                        st.warning(
                            "Gemini API usage limit reached. "
                            "Please try again later."
                        )

                    elif error_code == 404:

                        st.error(
                            "The selected Gemini model is unavailable."
                        )

                    else:

                        st.error(
                            "AI recommendations are currently unavailable."
                        )

                    # Local debugging information
                    # Remove this section before deployment
                    with st.expander("View technical error details"):

                        if api_key:
                            error_message = error_message.replace(
                                api_key, "[HIDDEN]"
                            )

                        st.code(error_message)

# Footer
st.html("""
    <div class="footer">
        ResumeAI · Built with Python, Streamlit and Gemini AI
    </div>
""")
