import re


def extract_min_experience(jd_text: str):
    text = jd_text.lower()

    matches = re.findall(
        r"(?:minimum|at least)?\s*(\d+)\+?\s*(?:years|yrs)",
        text
    )

    if matches:
        return float(min(int(m) for m in matches))

    return None
