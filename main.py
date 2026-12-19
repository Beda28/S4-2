from src.load    import load
from src.extract import email, phone, date
from src.check   import check

def main():
    ext = load("extraction.json")
    # sen = load("sentiment.json")

    check(ext, email, "email")
    check(ext, phone, "phone")
    check(ext, date , "date")
    

if __name__ == "__main__":
    main()