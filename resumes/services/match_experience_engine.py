def match_experience(resume_years, jd_min_years):
    if jd_min_years is None:
        return 1.0

    if resume_years is None:
        return 0.0

    if resume_years >= jd_min_years:
        return 1.0

    return round(resume_years / jd_min_years, 2)
