def match_skills(resume_skills, required_skills, nice_skills):
    resume_set = set(resume_skills)
    required_set = set(required_skills)
    nice_set = set(nice_skills)

    matched_required = resume_set & required_set
    matched_nice = resume_set & nice_set

    if not required_set:
        required_score = 1.0
    else:
        required_score = len(matched_required) / len(required_set)

    nice_score = (
        len(matched_nice) / len(nice_set)
        if nice_set else 0.0
    )

    return {
        "required_score": round(required_score, 2),
        "nice_score": round(nice_score, 2),
        "matched_required": list(matched_required),
        "missing_required": list(required_set - resume_set),
        "matched_nice": list(matched_nice),
    }
