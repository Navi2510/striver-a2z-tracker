from dryhelp import rec
o = []; out = []
def go(num, n, cur, st):
    if len(cur) == 2:
        ok = n == 0
        if ok: out.append(str(cur).replace(" ", ""))
        o.append(rec(st, out=list(out) or None, outname="ans", outok=[len(out) - 1] if ok else None, vars={"left": n}, check=f"{cur}: left {n}" + (" → save" if ok else " ≠ 0"), en="2 numbers chosen.", hi="2 numbers chun liye.", title=str(cur).replace(" ", ""))); return
    for d in range(num, 10):
        if d > n:
            o.append(rec(st or ["root"], out=list(out) or None, outname="ans", vars={"left": n}, check=f"{d} > {n} → stop loop", en="Bigger digits can't fit.", hi="Bade digits fit nahi.", title="break")); break
        go(d + 1, n - d, cur + [d], st + [f"take {d}"])
go(1, 5, [], [])
o.append(rec([], out=out, outname="ans", final=True, en="[1, 4] and [2, 3].", hi="[1, 4] aur [2, 3]."))
DRY = {"optimal": {"input": "k = 2, n = 5", "steps": o}}
