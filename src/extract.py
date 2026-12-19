import re
from src import norm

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

    res = re.findall(pat, text)
    return [s for s in res if norm.date(s) is not None]

def money(text):
    pat = r"(?:\d[\d,]*[억만천백십]*\s*)+원|\$\d[\d,]*(?:\.\d+)?"
    return re.findall(pat, text)

def url(text):
    pat = r'(?:https?://|www\.)[^\s<>"()]+'
    return re.findall(pat, text)