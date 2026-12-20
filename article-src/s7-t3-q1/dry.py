from dryhelp import rec, arr
S = "aab"
o = []; out = []
def pal(x): return x == x[::-1]
def go(start, cur, st):
    if start == 3:
        out.append("|".join(cur)); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], check="start == 3 → save " + "|".join(cur), en="Full partition.", hi="Full partition.", title="|".join(cur))); return
    for end in range(start, 3):
        piece = S[start:end + 1]
        if pal(piece): go(end + 1, cur + [piece], st + [f'"{piece}"'])
        else: o.append(rec(st or ["root"], extra=[arr(list(S), "s", hl=list(range(start, end + 1)))], out=list(out) or None, outname="ans", check=f'"{piece}" is not a palindrome', en="Can't cut here.", hi="Yahan cut nahi.", title=f'"{piece}" ✂'))
go(0, [], [])
o.append(rec([], out=out, outname="ans", final=True, en="a|a|b and aa|b.", hi="a|a|b aur aa|b."))
DRY = {"optimal": {"input": 's = "aab"', "steps": o}}
