SENIORITY_KEYWORDS = {
    "junior": ["junior", "entry", "fresher", "graduate"],
    "mid": ["mid", "intermediate"],
    "senior": ["senior", "sr", "experienced"],
    "lead": ["lead", "principal", "architect"]
}


def detect_seniority(jd_text: str):
    text = jd_text.lower()

    for level, keywords in SENIORITY_KEYWORDS.items():
        for kw in keywords:
            if kw in text:
                return level

    return "unknown"
