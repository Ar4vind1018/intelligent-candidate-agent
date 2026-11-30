

# Candidate Validation

def validate_candidate(candidate):

    required_fields = ["id", "name", "skills", "score"]

    for field in required_fields:

        if field not in candidate:
            return False

    if not isinstance(candidate["skills"], list):
        return False

    if not isinstance(candidate["score"], (int, float)):
        return False

    if candidate["score"] < 0 or candidate["score"] > 100:
        return False

    return True

candidates = [
    {
        "id": "C001",
        "name": "Arun",
        "skills": ["Python", "SQL", "ML"],
        "experience": 3,
        "score": 92,
        "priority": "High"
    },
    {
        "id": "C002",
        "name": "Rahul",
        "skills": ["Python", "Java", "SQL"],
        "experience": 2,
        "score": 85,
        "priority": "Medium"
    },
    {
        "id": "C003",
        "name": "Adithya",
        "skills": ["Python", "SQL", "ML"],
        "experience": 4,
        "score": 95,
        "priority": "High"
    },
    {
        "id": "C004",
        "name": "Vishnu",
        "skills": ["Excel", "SQL"],
        "experience": 1,
        "score": 78,
        "priority": "Low"
    }
]


# Function to get candidate data

def get_candidates():
    return candidates
