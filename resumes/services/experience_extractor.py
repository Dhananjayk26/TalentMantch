import re
from datetime import datetime

MONTH_MAP = {
    "jan": 1, "january": 1,
    "feb": 2, "february": 2,
    "mar": 3, "march": 3,
    "apr": 4, "april": 4,
    "may": 5,
    "jun": 6, "june": 6,
    "jul": 7, "july": 7,
    "aug": 8, "august": 8,
    "sep": 9, "september": 9,
    "oct": 10, "october": 10,
    "nov": 11, "november": 11,
    "dec": 12, "december": 12
}


def normalize_text(text: str) -> str:
    return (
        text.lower()
        .replace("–", "-")
        .replace("—", "-")
    )


def month_diff(sy, sm, ey, em):
    return (ey - sy) * 12 + (em - sm) + 1


def extract_experience_years(text: str):
    if not text:
        return None

    text = normalize_text(text)
    now = datetime.now()
    total_months = 0

    # 1️⃣ "5 years", "3+ yrs"
    years = re.findall(r"(\d+)\s*\+?\s*(?:years|yrs)", text)
    if years:
        return float(max(map(int, years)))

    # 2️⃣ MM/YYYY - MM/YYYY
    for sm, sy, em, ey in re.findall(
        r"(\d{2})/(\d{4})\s*-\s*(\d{2})/(\d{4})",
        text
    ):
        total_months += month_diff(
            int(sy), int(sm),
            int(ey), int(em)
        )

    # 3️⃣ Month YYYY - Month YYYY / Present
    for sm, sy, em, ey in re.findall(
        r"([a-zA-Z]+)\s+(\d{4})\s*-\s*([a-zA-Z]+)\s+(\d{4}|present)",
        text
    ):
        start_month = MONTH_MAP.get(sm[:3], 1)
        start_year = int(sy)

        if ey == "present":
            end_month = now.month
            end_year = now.year
        else:
            end_month = MONTH_MAP.get(em[:3], 1)
            end_year = int(ey)

        total_months += month_diff(
            start_year, start_month,
            end_year, end_month
        )

    # 4️⃣ YYYY - YYYY / Present
    for sy, ey in re.findall(
        r"(20\d{2})\s*-\s*(20\d{2}|present)",
        text
    ):
        start_year = int(sy)
        end_year = now.year if ey == "present" else int(ey)
        total_months += (end_year - start_year + 1) * 12

    if total_months > 0:
        return round(total_months / 12, 2)

    return None
