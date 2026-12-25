"""La reconnaissance écrit « 1,99€ » quand Grok dit « un euro quatre-vingt-dix-neuf » : remet les nombres en lettres, avec leurs instants"""
import re
U = "zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf".split(); D = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}
def cent(n):
    if n < 20: return U[n]
    if n < 70: d, u = divmod(n, 10); return D[d] + ("" if u == 0 else " et un" if u == 1 else "-" + U[u])
    if n < 80: return "soixante" + (" et onze" if n == 71 else "-" + U[n - 60])
    return "quatre-vingts" if n == 80 else "quatre-vingt-" + U[n - 80]
def lettres(n):
    r = []
    if n >= 1000: k, n = divmod(n, 1000); r.append(("" if k == 1 else lettres(k) + " ") + "mille")
    if n >= 100: k, n = divmod(n, 100); r.append(("" if k == 1 else U[k] + " ") + ("cents" if k > 1 and n == 0 else "cent"))
    return " ".join(r + ([cent(n)] if n or not r else []))
def dire(m):
    x = re.fullmatch(r"(\d+)(?:[,.h:](\d+))?\s*(€|euros?|%|h)?(\W*)", m.lower())
    if not x or int(x[1]) > 999999: return m
    a, b, u = int(x[1]), x[2], x[3] or ""; e = "€" in u or "euro" in u; heure = "h" in m.lower() or ":" in m
    if heure: return f"{lettres(a)} heure{'s' * (a > 1)}" + (f" {lettres(int(b))}" if b and int(b) else "") + x[4]
    if e: return f"{lettres(a)} euro{'s' * (a > 1)}" + (f" {lettres(int(b))}" if b and int(b) else "") + x[4]
    return lettres(a) + (f" virgule {lettres(int(b))}" if b else "") + (" pour cent" if u == "%" else "") + x[4]
def en_lettres(M):
    """M : [[mot, début, fin, …]] ; « 1 » + « ,99€ » réunis, puis découpés en mots au prorata de leur longueur"""
    R = []
    for m in M:
        if R and re.search(r"\d$", R[-1][0]) and re.match(r"[,.h:]\d|€|%|h\b", m[0]): R[-1] = [R[-1][0] + m[0], R[-1][1], m[2], *R[-1][3:]]
        else: R.append(list(m))
    S = []
    for m in R:
        w = dire(m[0].strip()).split() if re.search(r"\d", m[0]) else [m[0]]; n = sum(map(len, w)) or 1; t = m[1]
        for k in w: d = (m[2] - m[1]) * len(k) / n; S.append([k, round(t, 3), round(t + d, 3), *m[3:]]); t += d
    return S
if __name__ == "__main__":
    for x in ("1,99€", "35€", "80%", "8h30", "99", "2,", "1200", "71", "200€."): print(x, "→", dire(x))
    print(en_lettres([["payer", 0, .4], ["1", .4, .6], [",99€", .6, 1.8], ["pour", 1.8, 2]]))
