import re

def email(text):
    pat = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pat, text)

def phone(text):
    pat = r"(?<!\d)(?:02|0[1-6]\d)[ -]?\d{3,4}[ -]?\d{4}(?!\d)"
    return re.findall(pat, text)