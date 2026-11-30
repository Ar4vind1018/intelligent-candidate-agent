
from search import sort_by_score, similarity_search
from decision import check_eligibility, recommend_candidate
from logger import logger


# Main Agent Function

def run_agent(candidates, required_skills):

    logger.info("Candidate Agent initialized")

    try:

        # Step 1: Candidate data loaded
        logger.info("Candidate data loaded")

        # Step 2: Eligibility checking
        eligible_candidates = []

        for candidate in candidates:

            if check_eligibility(candidate, required_skills):
                eligible_candidates.append(candidate)

        logger.info("Eligibility check completed")

        # Step 3: Sort candidates
        sorted_candidates = sort_by_score(eligible_candidates)

        logger.info("Candidates sorted by score")

        # Step 4: Similarity matching
        results = similarity_search(
            sorted_candidates,
            required_skills
        )

        logger.info("Matching process completed")

        # Step 5: Display candidate results
        print("\nCandidate Results")
        print("-" * 40)

        for result in results:

            print(
                result["id"],
                "-> Score:",
                result["score"],
                "->",
                result["match_level"]
            )

        # Step 6: Agent decision
        recommended = recommend_candidate(
            candidates,
            required_skills
        )

        print("\nAgent Decision")
        print("-" * 40)

        if recommended:

            print("Recommended Candidate:", recommended["id"])
            print("Reason: Highest score + Strong skill match")

        else:

            print("No suitable candidate found")

        logger.info("Decision completed successfully")

        print("\nAgent Status: COMPLETED")

    except Exception as error:

        logger.error("Agent failed: %s", error)
        print("Agent encountered an error")
