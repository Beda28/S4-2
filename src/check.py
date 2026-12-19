def check(data, fn, key):
    cnt = 0

    for row in data:
        res = fn(row["text"])
        ans = row["expected"][key]

        if res == ans: cnt += 1
        
        if row["category"] == key:
            print(f"\n문장: {row['text']}")
            print(f"추출: {res}")
            print(f"정답: {ans}")

    print(f"\n{key} 결과 일치: {cnt}/{len(data)}")
    return cnt