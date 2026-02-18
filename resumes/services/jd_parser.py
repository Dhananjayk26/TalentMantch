from .jd_skill_extractor import extract_jd_skills
from .jd_experience_extractor import extract_min_experience
from .jd_seniority_detector import detect_seniority
from .jd_role_normalizer import normalize_jd_role


def parse_job_description(jd_text: str):
    required, nice = extract_jd_skills(jd_text)

    return {
        "required_skills": required,
        "nice_to_have_skills": nice,
        "min_experience_years": extract_min_experience(jd_text),
        "seniority": detect_seniority(jd_text),
        "normalized_role": normalize_jd_role(jd_text),
    }
