def match_role(resume_role, jd_role):
    if not resume_role or not jd_role:
        return 0.0

    if resume_role == jd_role:
        return 1.0

    # related roles (soft alignment)
    related_roles = {
        "backend engineer": ["software engineer"],
        "software engineer": ["backend engineer"],
    }

    if resume_role in related_roles.get(jd_role, []):
        return 0.7

    return 0.0
