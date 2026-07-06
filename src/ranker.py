from scoring import calculate_score
from llm_reasoning import explain_match

def rank_candidates(job_description, resumes):

    results = []

    for resume in resumes:

        score = calculate_score(job_description, resume["text"])

        reason = explain_match(
            job_description,
            resume["text"],
            score
        )

        results.append({
            "Candidate": resume["name"],
            "Score": score,
            "Reason": reason
        })

    results.sort(key=lambda x: x["Score"], reverse=True)

    return results