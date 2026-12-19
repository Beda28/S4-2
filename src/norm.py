from datetime import datetime

def date(text):
    text = "".join(text.split())
    fmts = ("%Y-%m-%d", "%Y/%m/%d", "%Y년%m월%d일")

    for fmt in fmts:
        try:
            dt = datetime.strptime(text, fmt)
            return dt.date().isoformat()
        except ValueError: continue

    return None