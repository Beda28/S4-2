import re

def tok(text):
    pat = r"[가-힣a-zA-Z]+|[.!?]"
    return re.findall(pat, text.lower())

def prep(data):
    docs = []

    for row in data:
        doc = row.copy()
        doc["tok"] = tok(row["text"])
        docs.append(doc)

    return docs