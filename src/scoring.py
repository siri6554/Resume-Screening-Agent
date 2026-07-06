from sklearn.metrics.pairwise import cosine_similarity
from embedding import get_embedding


def calculate_score(job_description, resume_text):
    """
    Returns similarity score between JD and Resume.
    """

    jd_embedding = get_embedding(job_description)
    resume_embedding = get_embedding(resume_text)

    score = cosine_similarity(
        [jd_embedding],
        [resume_embedding]
    )[0][0]

    return float(round(score * 100, 2))