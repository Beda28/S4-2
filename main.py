from src.load    import load
from src.extract import email, phone, date, money, url
from src.check   import check

def main():
    ext = load("extraction.json")
    # sen = load("sentiment.json")

    jobs = [
        (email, "email" ),
        (phone, "phone" ),
        (date , "date"  ),
        (money, "amount"),
        (url  , "url"   )
    ]
    for fn, key in jobs: check(ext, fn, key)

if __name__ == "__main__":
    main()