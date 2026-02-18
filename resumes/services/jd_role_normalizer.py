from resumes.services.role_normalizer import normalize_role


def normalize_jd_role(jd_text: str):
    return normalize_role(jd_text)
