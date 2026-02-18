import re

# -----------------------------
# Text Normalization
# -----------------------------
def normalize_text(text: str) -> str:
    print("🔥 PROFILE EXTRACTOR CALLED 🔥")
    # remove emojis & non-ascii
    text = re.sub(r"[^\x00-\x7F]+", " ", text)
    # normalize multiple newlines
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()


# -----------------------------
# Header Definitions
# -----------------------------
SECTION_HEADERS = {
    "summary": [
        "summary",
        "professional summary",
        "objective",
    ],
    "skills": [
        "skills",
        "technical skills",
    ],
    "experience": [
        "experience",
        "professional experience",
        "work experience",
        "employment history",
        "work history",
        "career history",
        "experience & projects",
    ],
    "education": [
        "education",
        "academic background",
    ],
}


# -----------------------------
# Section Splitter
# -----------------------------
def split_sections(text: str) -> dict:
    lines = [l.strip() for l in text.split("\n")]
    sections = {k: [] for k in SECTION_HEADERS.keys()}
    current_section = None

    # stronger header detection: match header words inside the line (case-insensitive)
    for line in lines:
        line_lower = line.lower()
        matched = False

        for section, headers in SECTION_HEADERS.items():
            for h in headers:
                pattern = r"\b" + re.escape(h) + r"\b"
                if re.search(pattern, line_lower):
                    current_section = section
                    matched = True
                    break
            if matched:
                break

        if not matched and current_section:
            sections[current_section].append(line)

    # fallback: if experience not found, collect lines that contain date-like patterns
    if not sections.get("experience"):
        months = r"jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec"
        date_re = re.compile(rf"({months})\.?\s+\d{{4}}|\d{{2}}/\d{{4}}|\d{{4}}", re.IGNORECASE)
        exp_lines = [l for l in lines if date_re.search(l)]
        if exp_lines:
            sections["experience"] = exp_lines

    # join lines
    return {
        k: "\n".join(v).strip()
        for k, v in sections.items()
    }


# -----------------------------
# Name Extraction (STRUCTURAL)
# -----------------------------
def extract_name(text: str) -> str:
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    for line in lines[:6]:
        # remove role separators
        if "|" in line or "@" in line:
            continue

        # only alphabets and spaces
        if re.match(r"^[A-Za-z ]{3,40}$", line):
            words = line.split()
            if 1 < len(words) <= 4:
                return line.title()

    return ""


# -----------------------------
# Email Extraction
# -----------------------------
def extract_email(text: str) -> str:
    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return match.group(0) if match else ""


# -----------------------------
# Phone Extraction (LENIENT)
# -----------------------------
def extract_phone(text: str) -> str:
    match = re.search(r"(\+?\d[\d\s\-]{8,}\d)", text)
    if not match:
        return ""

    phone = re.sub(r"\D", "", match.group())
    if len(phone) >= 10:
        return "+" + phone
    return ""


# -----------------------------
# Main Orchestrator
# -----------------------------
def extract_profile(raw_text: str) -> dict:
    clean_text = normalize_text(raw_text)

    sections = split_sections(clean_text)

    return {
        "name": extract_name(clean_text),
        "email": extract_email(clean_text),
        "phone": extract_phone(clean_text),
        "sections": sections,
    }
