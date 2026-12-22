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

def score(toks, lex):
    keys = sorted(lex, key=len, reverse=True)
    hits = []

    for i, t in enumerate(toks):
        for w in keys:
            if t.startswith(w):
                hits.append({
                    "i"   : i,
                    "tok" : t,
                    "word": w,
                    "val" : lex[w],
                })
                break
    
    val = sum(h["val"] for h in hits)
    return val, hits