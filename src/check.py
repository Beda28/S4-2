from src.sent import score, pred

def prf(tp, fp, fn):
    p = tp / (tp + fp) if tp + fp else 0
    r = tp / (tp + fn) if tp + fn else 0
    f = 2 * p * r / (p + r) if p + r else 0
    return p, r, f

def diff(res, ans):
    miss  = ans.copy()
    extra = []

    for v in res:
        if v in miss: miss.remove(v)
        else: extra.append(v)

    return len(res) - len(extra), extra, miss

def check(data, fn, key):
    tp = fp = nf = 0

    for row in data:
        res = fn(row["text"])
        ans = row["expected"][key]
        hit, extra, miss = diff(res, ans)

        tp += hit
        fp += len(extra)
        nf += len(miss)

    p, r, f = prf(tp, fp, nf)
    print(f"{key}: Precision {p:.3f} / Recall {r:.3f} / F1 {f:.3f}")
    return p, r, f

def stats(ans, tags):
    ok  = sum(a == t for a, t in zip(ans, tags))
    acc = ok / len(ans) if ans else 0
    fs  = []

    for c in (0, 1):
        tp = sum(a == c and t == c for a, t in zip(ans, tags))
        fp = tags.count(c) - tp
        fn = ans .count(c) - tp
        fs.append(prf(tp, fp, fn)[2])

    return acc, sum(fs) / 2

def check_sent(data, lex):
    ans  = []
    tags = [[], []]

    for row in data:
        val, hits = score(row["tok"], lex)
        vals = (sum(h["base"] for h in hits), val)
        res  = [pred(v) for v in vals]

        ans.append(row["label"])
        for dst, tag in zip(tags, res): dst.append(tag)

    out = []

    for mode, ts in zip(("기본", "규칙 적용"), tags):
        acc, f = stats(ans, ts)

        print(f"{mode}: Accuracy {acc:.3f} / Macro F1 {f:.3f} / 미분류 {ts.count(None)}")

        out.append((acc, f))

    return out
