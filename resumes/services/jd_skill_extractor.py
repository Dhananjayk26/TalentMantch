from resumes.services.skill_extractor import extract_skills

REQUIRED_HINTS = [
    "must have", "required", "mandatory", "need to have"
]

NICE_HINTS = [
    "nice to have", "good to have", "preferred", "optional", "plus"
]


def extract_jd_skills(jd_text: str):
    text = jd_text.lower()

    all_skills = extract_skills(text)

    required = []
    nice_to_have = []

    for skill in all_skills:
        for hint in REQUIRED_HINTS:
            if hint in text:
                required.append(skill)
                break
        else:
            nice_to_have.append(skill)

    # If JD doesn’t specify required/nice → assume all required
    if not required:
        required = all_skills
        nice_to_have = []

    return list(set(required)), list(set(nice_to_have))