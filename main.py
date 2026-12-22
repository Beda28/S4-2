from src.load    import load
from src.extract import email, phone, date, money, url
from src.check   import check, check_sent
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

    for fn, key in jobs: check(ext, fn, key)

    check_sent(sen, lex)

if __name__ == "__main__":
    main()