from src.load    import load
from src.extract import email, phone, date, money, url
from src.check   import check
from src.sent    import prep, score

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

    for row in sen:
        val, hits = score(row["tok"], lex)
        
        print(f"\n[{row['id']}] {row['text']}")
        print(hits)
        print(f"기본 점수: {val}")

if __name__ == "__main__":
    main()