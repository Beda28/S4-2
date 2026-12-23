from src.load    import load
from src.extract import email, phone, date, money, url
from src.check   import show_ext, check_ext, check_sent
from src.sent    import prep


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

    print(f"\n테스트 데이터: 총 {len(ext) + len(sen)}문장")
    print(f"extraction.json: {len(ext)}문장 / sentiment.json: {len(sen)}문장")
    show_ext(ext, jobs)
    check_ext(ext, jobs)

    print("")
    check_sent(sen, lex)

if __name__ == "__main__":
    main()
