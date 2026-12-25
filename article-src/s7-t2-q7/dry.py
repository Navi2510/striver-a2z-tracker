from dryhelp import rec
C = [2, 3]; T = 5
o = []; out = []
def go(i, t, cur, st):
    if t == 0:
        out.append(str(cur).replace(" ", "")); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], vars={"target": 0}, check=f"target 0 → save {cur}", en="Found one.", hi="Ek mila.", title=str(cur).replace(" ", ""))); return
    if i == len(C):
        o.append(rec(st, out=list(out) or None, outname="ans", vars={"target": t}, check="no candidates left", en="Dead end.", hi="Dead end.", title="end")); return
    if C[i] <= t: go(i, t - C[i], cur + [C[i]], st + [f"pick {C[i]}"])
    else: o.append(rec(st, out=list(out) or None, outname="ans", vars={"target": t}, check=f"{C[i]} > {t} → can't pick", en="Too big.", hi="Bahut bada.", title=f"{C[i]} ✂"))
    go(i + 1, t, cur, st + [f"skip {C[i]}"])
go(0, T, [], [])
o.append(rec([], out=out, outname="ans", final=True, en="Only [2, 3] makes 5.", hi="Sirf [2, 3] se 5."))
DRY = {"optimal": {"input": "candidates = [2, 3], target = 5", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

c = [2, 3]; ans = []
t = RT("node = i,target; label = cur; pick keeps i (reuse), skip moves to i+1")
def go(i, tg, cur, edge):
    t.call(f"{i},{tg}", edge=edge, lab=S(cur))
    if tg == 0:
        ans.append(S(cur))
        t.snap(f"target 0 → save {S(cur)}", en="Found a combination.", hi="Combination mila.", title=f"save {S(cur)}", arrays=[lst(cur, "cur"), lst(ans, "ans", ok=[len(ans) - 1])], vars={"i": i, "target": tg})
        t.ret("✓"); return
    if i == len(c):
        t.snap(f"i = {i} == n, target {tg} left → return", en="Out of candidates.", hi="Candidates khatam.", title="end", arrays=[lst(cur, "cur"), lst(ans, "ans")], vars={"i": i, "target": tg})
        t.ret("✗"); return
    if c[i] <= tg:
        t.snap(f"c[{i}] = {c[i]} ≤ {tg} → pick, stay at i = {i}", en="Pick (can reuse).", hi="Pick (dobara le sakte).", title=f"pick {c[i]}", arrays=[lst(cur, "cur"), lst(ans, "ans")], vars={"i": i, "target": tg, "c[i]": c[i]})
        go(i, tg - c[i], cur + [c[i]], f"+{c[i]}")
    else:
        t.snap(f"c[{i}] = {c[i]} > {tg} → cannot pick", en="Too big.", hi="Bahut bada.", title="no pick", arrays=[lst(cur, "cur"), lst(ans, "ans")], vars={"i": i, "target": tg, "c[i]": c[i]})
    t.snap(f"skip c[{i}] → move to i = {i + 1}", en="Skip.", hi="Skip.", title=f"skip {c[i]}", arrays=[lst(cur, "cur"), lst(ans, "ans")], vars={"i": i, "target": tg})
    go(i + 1, tg, cur, "✗")
    t.ret()
go(0, 5, [], None)
t.snap("done", en="[2,3] is the only combination.", hi="Sirf [2,3].", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": "candidates = [2, 3], target = 5", "steps": t.steps()}
