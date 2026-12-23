from src.sent import score, pred

def show_ext(data, jobs):
    fns = {key: fn for fn, key in jobs}
    ids = ("ext-014", "ext-023", "ext-034")

    print("\n[탐지·변환 예시]")
    for row in data:
        if row["id"] not in ids: continue
        key = row["category"]
        res = fns[key](row["text"])
        print(f"{key:<6}: {row['text']}")
        print(f"        → {res}")

def prf(tp, fp, fn):
    p = tp / (tp + fp)      if tp + fp else 0
    r = tp / (tp + fn)      if tp + fn else 0
    f = 2 * p * r / (p + r) if p  + r  else 0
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

    return tp + nf, tp + fp, prf(tp, fp, nf)

def check_ext(data, jobs):
    rows = [(key, *check(data, fn, key)) for fn, key in jobs]

    print("")
    for key, ans, cnt, _ in rows:
        n = sum(row["category"] == key for row in data)
        print(f"{key:<6}: 해당 유형 {n:2d}문장 / 정답 정보 {ans:2d}개 / 전체 추출 {cnt:2d}개")

    print("")
    for key, _, _, res in rows:
        p, r, f = res
        print(f"{key:<6}: Precision {p:.3f} / Recall {r:.3f} / F1 {f:.3f}")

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

    for mode, ts in zip(("기본", "규칙"), tags):
        acc, f = stats(ans, ts)

        print(f"{mode:<4}: Accuracy {acc:.3f} / Macro F1 {f:.3f} / 미분류 {ts.count(None):2d}")

        out.append((acc, f))

    return out
