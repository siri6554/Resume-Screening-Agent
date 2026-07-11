                                  🤖 AI Resume Screening Agent
                                  
**Overview**
The AI Resume Screening Agent is an intelligent recruitment assistant that helps recruiters rank multiple resumes against a given Job Description (JD). It uses semantic similarity with Sentence Transformers to compare resumes and Groq Llama 3.3 to generate recruiter-style explanations, making the screening process faster, more consistent, and easier to understand.

 **Features**
  * Upload a Job Description (TXT, PDF, DOCX)
  * Upload multiple resumes (TXT, PDF, DOCX)
  * Automatically extract text from uploaded files
  * Generate semantic embeddings using Sentence Transformers
  * Calculate resume similarity using Cosine Similarity
  * Rank candidates based on relevance to the job description
  * Generate AI-powered explanations using Groq Llama 3.3
  * Display candidate rankings with match scores and recommendations
  * Download ranked results as a CSV file
  * Architecture

**The application follows the workflow below:**
Job Description + Resumes
            │
            ▼
      Text Extraction
            │
            ▼
 Sentence Transformer Embeddings
            │
            ▼
    Cosine Similarity Scoring
            │
            ▼
     Candidate Ranking
            │
            ▼
     Groq LLM Analysis
            │
            ▼
  Final Ranking + AI Explanation
            │
            ▼
      CSV Export
      
**Tech Stack**
-Programming Language
    Python

-Frontend
    Streamlit

-AI Models
    Sentence Transformers (all-MiniLM-L6-v2)
    Groq Llama 3.3 70B Versatile

-Libraries
    Streamlit
    Sentence Transformers
    Scikit-learn
    Pandas
    PyPDF
    Python-docx
    Python-dotenv
    Groq SDK

**Folder Structure**
ResumeScreeningAgent/

├── src/
│   ├── app.py
│   ├── parser.py
│   ├── embedding.py
│   ├── scoring.py
│   ├── ranker.py
│   └── llm_reasoning.py
│
├── sample_data/
│   ├── Job_Description.txt
│   ├── Resume1.pdf
│   ├── Resume2.docx
│   └── Resume3.pdf
│
├── uploads/
├── output/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

**Environment Variables**
-Create a .env file in the project root and add your Groq API key:
    GROQ_API_KEY=your_api_key_here

You can obtain a free API key from the Groq Developer Console.

**How to Run**
-Run the Streamlit application using:
    streamlit run src/app.py
The application will open automatically in your default web browser.

**Usage**
  * Launch the application.
  * Upload a Job Description.
  * Upload one or more candidate resumes.
  * Click Rank Candidates.
  * View the ranked candidates along with similarity scores and AI-generated explanations.
  * Download the results as a CSV file.
  * Scoring Method

The resume screening process follows these steps:

  * Extract text from the uploaded Job Description and resumes.
  * Generate semantic embeddings using the all-MiniLM-L6-v2 Sentence Transformer model.
  * Compute Cosine Similarity between the Job Description and each resume.
  * Rank candidates based on similarity scores.
  * Use Groq Llama 3.3 to generate explanations including matched skills, missing skills, strengths, weaknesses, and hiring recommendations.

**Sample Output**
Rank	Candidate	     Match Score
1	    Resume_A.pdf	 88.45%
2	    Resume_B.docx	 76.32%
3	    Resume_C.pdf	 65.18%

**Example AI Analysis**
-Matched Skills:
• Python
• SQL
• Git

-Missing Skills:
• Docker
• Machine Learning

-Recommendation:
Recommended

-Summary:
The candidate demonstrates strong programming fundamentals and relevant technical skills but lacks experience in some preferred AI technologies.

**Design Choices**
  * Sentence Transformers were selected because they understand the semantic meaning of text, enabling more accurate resume matching than simple keyword searches.
  * Cosine Similarity provides a simple and effective method to measure how closely a resume matches a job description.
  * Groq Llama 3.3 was used to generate recruiter-style explanations, making the ranking process transparent and easier to interpret.
  * Streamlit was chosen for its simplicity, allowing rapid development of an interactive web application.

**Trade-offs**
-Current Limitations
  * Similarity is calculated using overall document embeddings rather than section-wise analysis.
  * Scanned PDFs requiring OCR are not supported.
  * The system does not separately score experience, education, or certifications.

**Why This Approach?**
The focus was to build a reliable, end-to-end AI agent within the 24-hour challenge. Prioritizing semantic matching and AI-generated explanations provided a practical and functional solution while keeping the implementation simple and maintainable.

**Future Improvements**
  * Support OCR for scanned PDF resumes.
  * Extract and score individual skills, education, and experience separately.
  * Add experience-based weighted scoring.
  * Integrate a recruiter dashboard with candidate filters.
  * Store screening history in a database.
  * Automatically email shortlisted candidates.
  * Deploy the application on Streamlit Cloud or another cloud platform.
 
**Screenshots**
![Homepage](home_page.png)
![JD_Resume-preview](<JD_resume preview.png>)
![candidtates_ranking](Candidate_rankings.png)
![AI_analysis-1](<AI_analysis 1.png>)
![AI_analysis-2](<AI_Analysis 2.png>)

**Author**
Name: Sirisha G L
Project: AI Resume Screening Agent
Challenge: Rooman Technologies – Junior AI Research Associate 24-Hour AI Agent Challenge
