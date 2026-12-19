from src.load    import load
from src.extract import email, phone
from src.check   import check

def main():
    ext = load("extraction.json")
    # sen = load("sentiment.json")

    check(ext, email, "email")
    check(ext, phone, "phone")
    

if __name__ == "__main__":
    main()