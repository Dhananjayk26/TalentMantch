ROLE_MAP = {
    "backend engineer": ["backend", "django", "fastapi", "api"],
    "frontend engineer": ["frontend", "react", "angular", "ui"],
    "data analyst": ["data analyst", "sql", "excel", "power bi"],
    "data scientist": ["data scientist", "machine learning", "ml"],
    "devops engineer": ["devops", "docker", "kubernetes", "ci/cd"],
    "software engineer": ["software engineer", "developer"]
}

def normalize_role(text: str) -> str:
    text = text.lower()

    for role, keywords in ROLE_MAP.items():
        for keyword in keywords:
            if keyword in text:
                return role

    return "unknown"

