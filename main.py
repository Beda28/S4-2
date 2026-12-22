from src.load    import load
from src.extract import email, phone, date, money, url
from src.check   import check
from src.sent    import prep, score, pred

def main():
    ext = load("extraction.json")
    sen = prep(load("sentiment.json"))
    lex = load("lexicon.json")

    jobs = [
        (email, "email" ),
        (phone, "phone" ),
        (date , "date"  ),
        (money, "amount"),
        (url  , "url"   )
    ]
    for fn, key in jobs: check(ext, fn, key)

    names = {1: "긍정", 0: "부정", None: "미분류"}

    for row in sen:
        val, hits = score(row["tok"], lex)
        base = sum(h["base"] for h in hits)
        tag  = pred(val)
        
        print(f"\n[{row['id']}] {row['text']}")
        print(hits)
        print(f"기본 점수: {base} / 규칙 적용: {val}")
        print(f"판정: {names[tag]} / 정답: {names[row['label']]}")

if __name__ == "__main__":
    main()