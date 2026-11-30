
from candidate import get_candidates
from agent import run_agent
from logger import logger


# Job Requirements

job_position = "Data Scientist"

required_skills = ["Python", "SQL", "ML"]


# Main Program

def main():

    print("=" * 55)
    print("INTELLIGENT CANDIDATE PROCESSING & AGENT DEPLOYMENT FRAMEWORK")
    print("=" * 55)

    print("\nProject Started...")

    try:

        # Get candidate data
        candidates = get_candidates()

        # Run the candidate agent
        run_agent(candidates, required_skills)

    except Exception as error:

        logger.error("Application error: %s", error)


if __name__ == "__main__":
    main()
