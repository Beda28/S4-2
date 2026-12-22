def check(data, fn, key):
    cnt = 0

    for row in data:
        res = fn(row["text"])
        ans = row["expected"][key]

        if res == ans: cnt += 1
        if res: print(res)

    return cnt
