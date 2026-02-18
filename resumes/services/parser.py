from .preprocess import preprocess_text
from .contact_extractor import extract_email, extract_phone
from .section_extractor import extract_resume_sections
from .skill_extractor import extract_skills

def parse_resume(raw_text):
    clean_text = preprocess_text(raw_text)

    email = extract_email(clean_text)
    phone = extract_phone(clean_text)

    sections = extract_resume_sections(clean_text)
    skills = extract_skills(sections.get("skills", ""))

    return {
        "email": email,
        "phone": phone,
        "skills": skills,
        "experience_text": sections.get("experience", ""),
        "education_text": sections.get("education", ""),
    }

