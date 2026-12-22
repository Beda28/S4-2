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


def adj(toks, i, val):
    amp  = ("매우", "정말", "아주", "너무")
    t    = toks[i]
    prev = toks[i - 1] if i else ""
    aft  = toks[i + 1:i + 4]
    nxt  = aft[0] if aft else ""
    n    = int(prev in ("안", "못"))

    if t.endswith("지"):
        if nxt.startswith(("않", "못")): n += 1
        if (len(aft) == 3 and aft[0] == "않은"
            and aft[1] in ("것은", "건")
            and aft[2].startswith(("아니", "아닙"))):
            n += 1

    if n % 2: val = -val

    mod = prev
    if prev in ("안", "못"):
        mod = toks[i - 2] if i > 1 else ""
    if mod in amp: val *= 1.5

    return val

def score(toks, lex, rule=True):
    keys = sorted(lex, key=len, reverse=True)
    hits = []

    for i, t in enumerate(toks):
        for w in keys:
            if not t.startswith(w): continue

            base = lex[w]
            val  = adj(toks, i, base) if rule else base

            hits.append({
                "i"   : i,
                "tok" : t,
                "word": w,
                "base": base,
                "val" : val,
            })
            break

    val = sum(h["val"] for h in hits)
    return val, hits

def pred(val):
    if val > 0: return 1
    if val < 0: return 0
    return None