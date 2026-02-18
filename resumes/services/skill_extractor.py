from django.conf import settings
import json
import os

TAXONOMY_PATH = os.path.join(
    settings.BASE_DIR,
    "resumes",
    "data",
    "skills_taxonomy.json"
)

with open(TAXONOMY_PATH, "r") as f:
    SKILL_TAXONOMY = json.load(f)


def extract_skills(text: str):
    """
    Extract skills from resume text using taxonomy.
    Returns a list of normalized skill names.
    """
    text = text.lower()
    found_skills = []

    for skill_name, meta in SKILL_TAXONOMY.items():
        for synonym in meta["synonyms"]:
            if synonym in text:
                found_skills.append(skill_name)
                break  # avoid duplicate matches for same skill

    return list(set(found_skills))

