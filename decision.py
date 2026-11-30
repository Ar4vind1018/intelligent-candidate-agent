
from search import similarity_search


# Check Candidate Eligibility

def check_eligibility(candidate, required_skills):

    matched = 0

    for skill in required_skills:

        if skill in candidate["skills"]:
            matched += 1

    if candidate["score"] >= 70 and matched >= 2:
        return True

    return False


# Recommend Best Candidate

def recommend_candidate(candidates, required_skills):

    eligible_candidates = []

    for candidate in candidates:

        if check_eligibility(candidate, required_skills):
            eligible_candidates.append(candidate)

    results = similarity_search(
        eligible_candidates,
        required_skills
    )

    if results:
        return results[0]

    return None
