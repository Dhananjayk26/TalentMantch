from resumes.services.match_engine import calculate_match_score
from resumes.services.fit_classifier import classify_fit


def rank_resumes_for_jd(resumes, jd):
    ranked = []

    for resume in resumes:
        match = calculate_match_score(resume, jd)

        ranked.append({
            "candidate_id": resume.id,
            "resume_id": resume.id,
            "name": resume.name,
            "email": resume.email,
            "final_score": match["final_score"],
            "fit": classify_fit(match["final_score"]),
            "matched_required": match["skill_score"]["matched_required"],
            "missing_required": match["skill_score"]["missing_required"],
            "experience_score": match["experience_score"],
            "role_score": match["role_score"],
            "phone": resume.phone,
        })

    ranked.sort(key=lambda x: x["final_score"], reverse=True)
    return ranked

def filter_by_fit(ranked, fit_level):
    return [r for r in ranked if r["fit"] == fit_level]
