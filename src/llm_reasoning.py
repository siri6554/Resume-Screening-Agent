from groq import Groq
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def explain_match(job_description, resume_text, score):

    prompt = f"""
You are an expert HR Recruiter.

Analyze the resume against the job description.

Job Description:
{job_description}

Resume:
{resume_text}

Similarity Score:
{score}

Explain:

1. Why the candidate received this score.
2. Which required skills match.
3. Which important skills are missing.
4. Give a recommendation:
   - Highly Recommended
   - Recommended
   - Not Recommended

Keep the answer under 120 words.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=200
    )

    return response.choices[0].message.content