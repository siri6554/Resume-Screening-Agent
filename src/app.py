from ranker import rank_candidates
import pandas as pd
import streamlit as st
import os
from parser import extract_text

# Create upload folders
os.makedirs("uploads/jd", exist_ok=True)
os.makedirs("uploads/resumes", exist_ok=True)

st.set_page_config(page_title="Resume Screening Agent", page_icon="📄")

st.title("🤖 AI Resume Screening Agent")

st.caption("Semantic Resume Matching using Sentence Transformers + Groq AI")

st.write("Upload a Job Description and multiple resumes for AI-powered ranking.")

jd = st.file_uploader(
    "📄 Upload Job Description",
    type=["txt", "pdf", "docx"]
)

resumes = st.file_uploader(
    "📁 Upload Resumes",
    type=["txt", "pdf", "docx"],
    accept_multiple_files=True
)

if st.button("🚀 Rank Candidates"):

    if jd is None:
        st.error("Please upload a Job Description.")
        st.stop()

    if len(resumes) == 0:
        st.error("Please upload at least one resume.")
        st.stop()

    # Save JD
    jd_path = f"uploads/jd/{jd.name}"

    with open(jd_path, "wb") as f:
        f.write(jd.getbuffer())

    # Save resumes
    resume_paths = []

    for resume in resumes:

        path = f"uploads/resumes/{resume.name}"

        with open(path, "wb") as f:
            f.write(resume.getbuffer())

        resume_paths.append(path)

    st.success("Files uploaded successfully!")
    st.info(f"📂 Total resumes uploaded: {len(resume_paths)}")

    # Read JD
    jd_text = extract_text(jd_path)

    st.subheader("Job Description")
    st.text_area("JD", jd_text, height=250)

    st.subheader("Resume Preview")

    for path in resume_paths:

        text = extract_text(path)

        st.write(f"### {os.path.basename(path)}")

        st.text_area(
            os.path.basename(path),
            text[:800],
            height=200
        )

    # -----------------------------
    # Ranking starts HERE
    # -----------------------------

    resume_data = []

    for path in resume_paths:

        text = extract_text(path)

        resume_data.append({
            "name": os.path.basename(path),
            "text": text
        })

    with st.spinner("🤖 AI is analyzing resumes... Please wait..."):

       ranking = rank_candidates(jd_text, resume_data)

    st.subheader("🏆 Candidate Rankings")

    df = pd.DataFrame(ranking)

    st.dataframe(df)

    st.download_button(
        label="Download Ranking CSV",
        data=df.to_csv(index=False),
        file_name="ranked_candidates.csv",
        mime="text/csv"
    )
    st.subheader("📋 AI Analysis")

    for candidate in ranking:

        score = candidate["Score"]
        reason = candidate["Reason"]

        st.subheader(candidate["Candidate"])

        st.write(f"### 📊 Match Score: {score:.2f}%")

        st.progress(int(round(score)))

        st.write(reason)

        if "Highly Recommended" in reason:
            st.success("🟢 Highly Recommended")
        elif "Not Recommended" in reason:
            st.error("🔴 Not Recommended")
        else:
            st.warning("🟡 Recommended")

        st.divider()