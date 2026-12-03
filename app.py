import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from resume_parser import extract_resume_text
from skill_extractor import extract_skills, flatten_skills
from job_matcher import load_job_roles, rank_roles, role_skill_gap
from roadmap_generator import generate_roadmap

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")
st.title("📄 AI Resume Analyzer & Job Recommendation System")
st.caption("An educational tool to compare resume skills with selected job-role requirements.")

with st.sidebar:
    st.header("About this project")
    st.write("Upload a PDF or DOCX resume to explore skill matches, role recommendations and learning topics.")
    st.info("Match scores are estimates based on text similarity. They are not hiring decisions.")

uploaded = st.file_uploader("Upload your resume", type=["pdf", "docx"])
if uploaded:
    try:
        raw_text = extract_resume_text(uploaded, uploaded.name)
        if not raw_text.strip():
            st.error("No selectable text was found. If this is a scanned PDF, use an OCR-readable version.")
            st.stop()

        grouped = extract_skills(raw_text)
        roles = load_job_roles()
        ranked = rank_roles(raw_text, grouped, roles)
        st.success(f"Successfully extracted text from: {uploaded.name}")

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Detected skills")
            if grouped:
                for category, skills in grouped.items():
                    st.markdown(f"**{category}:** " + ", ".join(skills))
            else:
                st.warning("No skills from the built-in dictionary were detected. Add relevant skills to your resume or extend data/skill_dictionary.csv.")
        with col2:
            st.subheader("Top 3 recommended roles")
            st.dataframe(ranked[["job_role", "match_score"]].head(3).rename(
                columns={"job_role": "Job role", "match_score": "Match score (%)"}),
                use_container_width=True, hide_index=True)

        st.subheader("Role match overview")
        chart_data = ranked[["job_role", "match_score"]].set_index("job_role")
        st.bar_chart(chart_data)

        selected_role = st.selectbox("Choose a target role for skill-gap analysis", roles["job_role"].tolist())
        selected = roles.loc[roles["job_role"] == selected_role].iloc[0]
        found, missing = role_skill_gap(grouped, selected["required_skills"])
        a, b = st.columns(2)
        with a:
            st.markdown("**Skills found**")
            st.write(", ".join(found) if found else "No listed required skills detected.")
        with b:
            st.markdown("**Skills to develop**")
            st.write(", ".join(missing) if missing else "No gaps found in the current skill list.")

        st.subheader("Suggested learning roadmap")
        for i, item in enumerate(generate_roadmap(missing), start=1):
            st.write(f"{i}. {item}")

        report = [
            "AI RESUME ANALYZER - SUMMARY",
            f"File: {uploaded.name}",
            f"Detected skills: {', '.join(flatten_skills(grouped)) or 'None'}",
            "",
            "ROLE MATCHES:"
        ]
        report += [f"{r.job_role}: {r.match_score}%" for r in ranked.itertuples()]
        report += ["", f"TARGET ROLE: {selected_role}", f"Skills found: {', '.join(found)}",
                   f"Skills to develop: {', '.join(missing)}", "", "Note: Match scores are estimates."]
        st.download_button("Download analysis as TXT", "\n".join(report),
                           file_name="resume_analysis.txt", mime="text/plain")
        st.caption("Privacy: this demo processes the uploaded file in the app session and does not intentionally save it.")
    except Exception as exc:
        st.error(f"Could not analyze this file: {exc}")
else:
    st.info("Upload a resume to begin the analysis.")
    st.markdown("**Supported formats:** PDF and DOCX")
