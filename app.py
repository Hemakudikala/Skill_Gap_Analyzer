import streamlit as st
from resume_parser import extract_resume_text
from skill_extractor import extract_skills
st.title("🎯 Skill Gap Analyzer")

st.write("Upload your resume and paste a job description to identify matched skills, missing skills, and your overall skill match percentage")

resume = st.file_uploader(
    "Upload your Resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description"
)

if st.button("Analyze"):

    if resume is None:
        st.warning("Please upload your resume first.")

    else:
        resume_text = extract_resume_text(resume)

        st.success("Resume read successfully!")

        
        resume_skills = extract_skills(resume_text)

        job_skills = extract_skills(job_description)

        matched_skills = [skill for skill in job_skills if skill in resume_skills]

        missing_skills = [skill for skill in job_skills if skill not in resume_skills]

        if len(job_skills) > 0:
            match_percentage = (len(matched_skills) / len(job_skills)) * 100
        else:
            match_percentage = 0

        st.subheader("Detected Resume Skills")
        
        if resume_skills:
            for skill in resume_skills:
                st.info(skill)
        else:
            st.write("No skills detected.")

        st.subheader("Matched Skills")
        
        if matched_skills:
            for skill in matched_skills:
                st.success(skill)
        else:
            st.write("No matching skills found.")
        

        st.subheader("Missing Skills")

        if missing_skills:
            for skill in missing_skills:
                st.warning(skill)
        else:
            st.success("No missing skills!")
        

        st.subheader("Skill Match Percentage")
        st.write(f"{match_percentage:.2f}%")

        st.progress(match_percentage / 100)

        st.subheader("Recommendations")

        if missing_skills:
            st.write("You can improve your profile by learning:")
            for skill in missing_skills:
                st.write(f"• {skill}")
        else:
            st.success("Great! You have all the required skills.")