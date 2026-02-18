from .match_skill_engine import match_skills
from .match_experience_engine import match_experience
from .match_role_engine import match_role


def calculate_match_score(resume, jd):
    skill_data = match_skills(
        resume.skills,
        jd.required_skills,
        jd.nice_to_have_skills
    )

    experience_score = match_experience(
        resume.total_experience_years,
        jd.min_experience_years
    )

    role_score = match_role(
        resume.normalized_role,
        jd.normalized_role
    )

    final_score = (
        skill_data["required_score"] * 40 +
        experience_score * 25 +
        role_score * 15 +
        skill_data["nice_score"] * 10 +
        10   # base consistency bonus
    )

    return {
        "final_score": round(final_score, 2),
        "skill_score": skill_data,
        "experience_score": experience_score,
        "role_score": role_score,
    }
