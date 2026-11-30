
# Sort candidates by score

def sort_by_score(candidates):

    return sorted(
        candidates,
        key=lambda c: c["score"],
        reverse=True
    )


# Sort candidates by priority

def sort_by_priority(candidates):

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    return sorted(
        candidates,
        key=lambda c: priority_order[c["priority"]]
    )


# Linear Search

def linear_search(candidates, search_id):

    for candidate in candidates:

        if candidate["id"] == search_id:
            return candidate

    return None


# Dictionary Lookup

def dictionary_lookup(candidate_dict, search_id):

    return candidate_dict.get(search_id)


# Similarity Search

def similarity_search(candidates, required_skills):

    results = []

    for candidate in candidates:

        matched = 0

        for skill in required_skills:

            if skill in candidate["skills"]:
                matched += 1

        if len(required_skills) == 0:
            similarity = 0
        else:
            similarity = (matched / len(required_skills)) * 100

        if similarity == 100:
            match_level = "High Match"

        elif similarity >= 50:
            match_level = "Partial Match"

        else:
            match_level = "Low Match"

        results.append({
            "id": candidate["id"],
            "name": candidate["name"],
            "score": candidate["score"],
            "priority": candidate["priority"],
            "similarity": similarity,
            "match_level": match_level
        })

    results.sort(
        key=lambda x: (x["similarity"], x["score"]),
        reverse=True
    )

    return results
