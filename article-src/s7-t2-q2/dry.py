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

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

n = 2
t = RT("all 2ⁿ·² strings; ✓ = valid, ✗ = rejected at the leaf", spread=0.6)
ans = []
def allg(cur, edge):
    t.call(cur or "·", edge=edge)
    if len(cur) == 2 * n:
        bal = 0; ok = True
        for c in cur:
            bal += 1 if c == "(" else -1
            if bal < 0: ok = False
        ok = ok and bal == 0
        if ok: ans.append(cur)
        t.snap(f"len 4: {cur} → " + ("valid, save" if ok else "invalid"), en="Check only at the leaf.", hi="Sirf leaf pe check.", title=cur, arrays=[lst(ans, "ans")], vars={"cur": cur})
        t.ret("✓" if ok else "✗"); return
    allg(cur + "(", "(")
    allg(cur + ")", ")")
    t.ret()
t.snap("generate every string of length 4, check each", en="16 leaves.", hi="16 leaves.", title="start", cur=None)
allg("", None)
t.snap("only 2 of 16 are valid — lots of wasted work", en="(()) and ()().", hi="(()) aur ()().", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["brute"] = {"input": "n = 2", "steps": t.steps()}
t = RT("only valid prefixes are built; label = open/close")
ans = []
def go(o, c, cur, edge):
    t.call(cur or "·", edge=edge, lab=f"{o}/{c}")
    if len(cur) == 2 * n:
        ans.append(cur)
        t.snap(f"len 4 → save {cur}", en="Every leaf is valid.", hi="Har leaf valid.", title=f"save {cur}", arrays=[lst(ans, "ans", ok=[len(ans) - 1])], vars={"open": o, "close": c, "cur": cur})
        t.ret("✓"); return
    if o < n:
        t.snap(f"cur = {cur or '∅'}: open {o} < n = {n} → add '('", en="Rule 1: open < n.", hi="Rule 1: open < n.", title=f"{cur or '·'} + (", arrays=[lst(ans, "ans")], vars={"open": o, "close": c, "cur": cur or "∅"})
        go(o + 1, c, cur + "(", "(")
    if c < o:
        t.snap(f"cur = {cur}: close {c} < open {o} → add ')'", en="Rule 2: close < open.", hi="Rule 2: close < open.", title=f"{cur} + )", arrays=[lst(ans, "ans")], vars={"open": o, "close": c, "cur": cur})
        go(o, c + 1, cur + ")", ")")
    t.ret()
go(0, 0, "", None)
t.snap("only valid prefixes were ever built", en="2 leaves, both valid.", hi="2 leaves, dono valid.", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": "n = 2", "steps": t.steps()}
