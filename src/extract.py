import re

def email(text):
    pat = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pat, text)

def phone(text):
    pat = r"(?<!\d)(?:02|0[1-6]\d)[ -]?\d{3,4}[ -]?\d{4}(?!\d)"
    return re.findall(pat, text)

def date(text):
    pat = (
        r"(?<!\d)(?:"
        r"\d{4}-\d{1,2}-\d{1,2}|"
        r"\d{4}/\d{1,2}/\d{1,2}|"
        r"\d{4}년\s*\d{1,2}월\s*\d{1,2}일"
        r")(?!\d)"
    )

    return re.findall(pat, text)