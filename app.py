import streamlit as st
from agent import extract_skills, assess_skill, generate_learning_plan, analyze_gap
from PyPDF2 import PdfReader
import docx

def read_resume(uploaded_file):
    if uploaded_file is not None:
        if uploaded_file.name.endswith(".pdf"):
            reader = PdfReader(uploaded_file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text

        elif uploaded_file.name.endswith(".docx"):
            doc = docx.Document(uploaded_file)
            return "\n".join([para.text for para in doc.paragraphs])

    return ""


st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title(" AI Resume Analyzer")
st.markdown("### Analyze resumes and get AI-powered insights instantly")

jd = st.text_area(" Job Description")
uploaded_file = st.file_uploader("Upload CandidateResume (PDF/DOCX)", type=["pdf", "docx"])

resume = ""
if uploaded_file:
    resume = read_resume(uploaded_file)
    st.success("Resume Uploaded successfully")
else:
    st.warning("Please upload a resume to continue")


if st.button("Analyze"):

    if not uploaded_file:
        st.error("Please upload a resume first")
        st.stop()
    with st.spinner("Analyzing resume..."):

        skills_data = extract_skills(jd, resume)

        jd_skills = skills_data["jd_skills"]
        resume_skills = skills_data["resume_skills"]
        with st.container():

            st.subheader(" Skills Assessment")
            col1, col2 = st.columns(2)

            with col1:
                st.write("**JD Skills**")
                st.write(", ".join(jd_skills))

            with col2:
                st.write("**Resume Skills**")
                st.write(", ".join(resume_skills))
    
    st.divider()

    common_skills = list(set(jd_skills) & set(resume_skills))
    st.write("###  Common Skills")

    if common_skills:
       st.write(", ".join(map(str, common_skills)))
    else:
         st.write("No matching skills found")
    score = int((len(common_skills) / len(jd_skills)) * 100)

    if score > 80:
        st.success(f"Match Score: {score}%")
    elif score > 50:
        st.warning(f"Match Score: {score}%")
    else:
        st.error(f"Match Score: {score}%")

    st.subheader(" Skill Assessment")
    for skill in common_skills[:2]:
        st.write(f"### {skill}")
        st.write(assess_skill(skill))

    st.divider()

    analysis = analyze_gap(jd_skills, resume_skills)
    st.subheader(" Gap Analysis")
    st.write(analysis)

    missing_skills = list(set(jd_skills) - set(resume_skills))

    if missing_skills:
        plan = generate_learning_plan(missing_skills)
        st.subheader(" Learning Recommendations")
        st.write(plan)
    else:
        st.success(" No major skill gaps!")