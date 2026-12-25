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

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

K, N = 2, 5; ans = []
t = RT("node = digits chosen; label = n left")
def go(num, n, cur, edge):
    t.call("".join(map(str, cur)) or "·", edge=edge, lab=f"n={n}")
    if len(cur) == K:
        ok = n == 0
        if ok: ans.append(S(cur))
        t.snap(f"size {K}: n left = {n} → " + ("save " + S(cur) if ok else "discard"), en="Size reached.", hi="Size poora.", title=S(cur), arrays=[lst(ans, "ans")], vars={"num": num, "n": n})
        t.ret("✓" if ok else "✗"); return
    for d in range(num, 10):
        if d > n:
            t.snap(f"d = {d} > n = {n} → stop loop", en="Prune.", hi="Prune.", title="break", arrays=[lst(ans, "ans")], vars={"num": num, "n": n, "d": d})
            break
        t.snap(f"try digit {d}: call num = {d + 1}, n = {n - d}", en="Pick digit d.", hi="Digit d lo.", title=f"+{d}", arrays=[lst(cur + [d], "cur"), lst(ans, "ans")], vars={"num": num, "n": n, "d": d})
        go(d + 1, n - d, cur + [d], f"+{d}")
    t.ret()
go(1, N, [], None)
t.snap("[1,4] and [2,3]", en="Done.", hi="Done.", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": "k = 2, n = 5", "steps": t.steps()}
