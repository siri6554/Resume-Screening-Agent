from llm_reasoning import explain_match

answer = explain_match(
    "Need Python and SQL skills",
    "Candidate knows Python and SQL.",
    95
)

print(answer)