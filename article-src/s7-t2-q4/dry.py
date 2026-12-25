
# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

arr = [1, 2, 1]; k = 2
t = RT("count(i, sum): node = i, label = sum → returned count")
def cnt(i, s, edge):
    t.call(f"{i}", edge=edge, lab=f"s={s}")
    if i == len(arr):
        r = 1 if s == k else 0
        t.snap(f"count({i}, {s}): end → sum {s} {'==' if r else '≠'} k = {k} → return {r}", en="Leaf returns 1 or 0.", hi="Leaf 1 ya 0 return.", title=f"ret {r}", vars={"i": i, "sum": s, "k": k})
        t.ret(f"s={s}→{r}"); return r
    t.snap(f"count({i}, {s}): left = pick {arr[i]}", en="Pick branch.", hi="Pick branch.", title=f"pick {arr[i]}", vars={"i": i, "sum": s})
    a = cnt(i + 1, s + arr[i], f"+{arr[i]}")
    t.snap(f"back at count({i}, {s}): pick side gave {a}; now not pick", en="Not-pick branch.", hi="Not-pick branch.", title="not pick", vars={"i": i, "sum": s, "pick": a})
    b = cnt(i + 1, s, "✗")
    t.snap(f"count({i}, {s}) = {a} + {b} = {a + b}", en="Add both sides.", hi="Dono side jodo.", title=f"= {a + b}", vars={"i": i, "sum": s, "pick": a, "notPick": b})
    t.ret(f"s={s}→{a + b}"); return a + b
r = cnt(0, 0, None)
t.snap(f"count(0, 0) = {r}", en="Count pattern: return l + r.", hi="Count pattern: l + r return.", final=True, vars={"count": r}, cur=None)
DRY["patterns"] = {"input": "arr = [1, 2, 1], k = 2 (count pattern)", "steps": t.steps()}
