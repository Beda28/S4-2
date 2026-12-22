import re
from datetime     import datetime
from decimal      import Decimal
from urllib.parse import urlsplit, urlunsplit


def host(text):
    pat = r"(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}"
    return re.fullmatch(pat, text) is not None


def email(text):
    pat = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    res = []

    for s in re.findall(pat, text):
        name, dom = s.split("@")
        rule = r"[a-zA-Z0-9_%+-]+(?:\.[a-zA-Z0-9_%+-]+)*"
        if not re.fullmatch(rule, name) or not host(dom): continue
        res.append(name + "@" + dom.lower())

    return res


def phone(text):
    pat = r"(?<!\d)(?:02|0[1-6]\d)[ -]?\d{3,4}[ -]?\d{4}(?!\d)"
    pats = (
        r"(010)(\d{4})(\d{4})",
        r"(02|0[3-6]\d)(\d{3,4})(\d{4})",
    )
    res = []

    for s in re.findall(pat, text):
        num = re.sub(r"[-\s]", "", s)
        for rule in pats:
            m = re.fullmatch(rule, num)
            if m:
                res.append("-".join(m.groups()))
                break

    return res


def date(text):
    pat = (
        r"(?<!\d)(?:"
        r"\d{4}-\d{1,2}-\d{1,2}|"
        r"\d{4}/\d{1,2}/\d{1,2}|"
        r"\d{4}년\s*\d{1,2}월\s*\d{1,2}일"
        r")(?!\d)"
    )
    fmts = ("%Y-%m-%d", "%Y/%m/%d", "%Y년%m월%d일")
    res = []

    for s in re.findall(pat, text):
        s = "".join(s.split())
        for fmt in fmts:
            try:
                dt = datetime.strptime(s, fmt)
            except ValueError: continue

            res.append(dt.date().isoformat())
            break

    return res


def money(text):
    pat = r"(?<![\d.,])(?:\d[\d,]*(?:\.\d+)?[억만천백십]*\s*)+원|\$\d[\d,]*(?:\.\d+)?"
    num = r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?"
    units = {
        "억"  : 100000000,
        "천만": 10000000,
        "백만": 1000000,
        "십만": 100000,
        "만"  : 10000,
        "천"  : 1000,
        "백"  : 100,
        "십"  : 10,
        ""    : 1,
    }
    rule = "(" + num + r")(억|천만|백만|십만|만|천|백|십)?"
    res = []

    for s in re.findall(pat, text):
        s = "".join(s.split())

        if s.startswith("$"):
            s = s[1:]
            if not re.fullmatch(num, s): continue

            val = Decimal(s.replace(",", ""))
            if val != val.quantize(Decimal("0.01")): continue
            res.append({"cur": "USD", "val": val})
            continue

        s = s[:-1]
        parts = re.findall(rule, s)
        if not parts or "".join(n + u for n, u in parts) != s: continue

        val  = Decimal(0)
        prev = 1000000000

        for n, u in parts:
            unit = units[u]
            if unit >= prev: break
            val += Decimal(n.replace(",", "")) * unit
            prev = unit
        else:
            if val == int(val):
                res.append({"cur": "KRW", "val": int(val)})

    return res


def url(text):
    pat = r'(?:https?://|www\.)[^\s<>"()]+'
    res = []

    for s in re.findall(pat, text):
        if s.startswith("www."): s = "https://" + s

        try:
            p = urlsplit(s)
            port = p.port
        except ValueError: continue

        if p.scheme not in ("http", "https", "ftp"): continue
        if not host(p.hostname or "") or p.username is not None: continue

        dom = p.hostname.lower()
        if port is not None: dom += ":" + str(port)

        res.append(urlunsplit((p.scheme, dom, p.path, p.query, p.fragment)))

    return res
