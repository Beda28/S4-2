from src.load import load
from src.extract import email
from src.check import check

def main():
    ext = load("extraction.json")
    # sen = load("sentiment.json")

    check(ext, email, "email")
    

if __name__ == "__main__":
    main()