from dryhelp import step, arr, rec
import itertools
b = []; ok = []
for p in itertools.product("()", repeat=4):
    s = "".join(p); bal = 0; good = True
    for ch in s:
        bal += 1 if ch == "(" else -1
        if bal < 0: good = False; break
    good = good and bal == 0
    if good: ok.append(s)
    if good or s in ("((((", "())(", ")()(", "(()("):
        b.append(step(arrays=[arr(list(s), "string", ok=[0, 1, 2, 3] if good else None, hl=None if good else [0, 1, 2, 3]), arr(ok or ["∅"], "ans")], check=s + (" balanced ✅" if good else " invalid ❌"), en="Validate at the end.", hi="End me validate.", title=s))
b.append(step(arrays=[arr(ok, "ans")], final=True, check="16 strings checked, 2 valid", en="(()) and ()()", hi="(()) aur ()()"))
o = []; out = []
def go(op, cl, cur, st):
    if len(cur) == 4:
        out.append(cur); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], vars={"open": op, "close": cl}, check=f"{cur} complete", en="Record.", hi="Record.", title=cur)); return
    if op < 2: go(op + 1, cl, cur + "(", st + [cur + "("])
    else: o.append(rec(st, out=list(out) or None, outname="ans", vars={"open": op, "close": cl}, check="open == n → no more '('", en="Can't open more.", hi="Aur open nahi.", title=f"{cur}+( ✂"))
    if cl < op: go(op, cl + 1, cur + ")", st + [cur + ")"])
    else: o.append(rec(st, out=list(out) or None, outname="ans", vars={"open": op, "close": cl}, check="close == open → ')' not allowed", en="Nothing to close.", hi="Close karne ko kuch nahi.", title=f"{cur}+) ✂"))
go(0, 0, "", [])
o.append(rec([], out=out, outname="ans", final=True, en="(()) and ()() — no invalid string was built.", hi="(()) aur ()() — koi invalid string nahi bani."))
DRY = {"brute": {"input": "n = 2", "steps": b}, "optimal": {"input": "n = 2", "steps": o}}
