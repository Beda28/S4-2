from src.load import load

def main():
    ext = load("extraction.json")
    sen = load("sentiment.json")

    print(f"정보 추출 데이터: {len(ext)}개")
    print(f"감정 분석 데이터: {len(sen)}개")
    

if __name__ == "__main__":
    main()