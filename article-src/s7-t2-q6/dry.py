from dryhelp import step, arr, rec
A = [4, 3, 1]
b = []
for m in range(1, 8):
    s = sum(A[i] for i in range(3) if m >> i & 1)
    hit = s == 4
    b.append(step(arrays=[arr(A, "arr", ok=[i for i in range(3) if m >> i & 1] if hit else None, hl=None if hit else [i for i in range(3) if m >> i & 1])], vars={"sum": s}, check=f"mask {m}: sum {s}" + (" == 4 → true" if hit else ""), en="Found." if hit else "Not 4.", hi="Mila." if hit else "4 nahi.", title=f"mask {m}"))
    if hit: break
b.append(step(vars={"answer": "true"}, final=True, en="Stopped at the first match.", hi="Pehle match pe stop."))
o = [rec(["solve(0, 0)"], extra=[arr(A, "arr", ptr={"i": 0})], check="sum 0 ≠ 4", en="Try pick 4 first.", hi="Pehle 4 pick.", title="start"),
     rec(["solve(0, 0)", "pick 4 → solve(1, 4)"], extra=[arr(A, "arr", ok=[0])], vars={"sum": 4}, check="sum 4 == k → true", en="Success immediately.", hi="Turant success.", title="pick 4"),
     rec(["solve(0, 0)"], vars={"returned": "true"}, check="pick returned true → return true", en="Not-pick is never tried.", hi="Not-pick try hi nahi hota.", title="stop"),
     rec([], vars={"answer": "true"}, final=True, en="2 calls instead of the full tree.", hi="Poore tree ki jagah 2 calls.")]
DRY = {"brute": {"input": "arr = [4, 3, 1], k = 4", "steps": b}, "optimal": {"input": "arr = [4, 3, 1], k = 4", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

arr = [4, 3, 1]; k = 4
t = RT("solve(i, sum): node = i, label = sum; stops at the first true")
def go(i, s, edge):
    t.call(f"{i}", edge=edge, lab=f"s={s}")
    if s == k and s != 0:
        t.snap(f"solve({i}, {s}): sum == k → return true", en="Found — stop everything.", hi="Mil gaya — sab ruko.", title="true", vars={"i": i, "sum": s, "k": k})
        t.ret(f"s={s} ✓"); return True
    if i == len(arr) or s > k:
        t.snap(f"solve({i}, {s}): " + ("end of array" if i == len(arr) else f"sum {s} > k") + " → false", en="Dead end.", hi="Dead end.", title="false", vars={"i": i, "sum": s})
        t.ret(f"s={s} ✗"); return False
    t.snap(f"solve({i}, {s}): try pick {arr[i]}", en="Pick first.", hi="Pehle pick.", title=f"pick {arr[i]}", vars={"i": i, "sum": s})
    if go(i + 1, s + arr[i], f"+{arr[i]}"):
        t.snap(f"pick side returned true → return true without trying not-pick", en="Short-circuit.", hi="Short-circuit.", title="true ↑", vars={"i": i, "sum": s})
        t.ret(f"s={s} ✓"); return True
    r = go(i + 1, s, "✗")
    t.ret(f"s={s} {'✓' if r else '✗'}"); return r
r = go(0, 0, None)
t.snap("true found at the first leaf of the pick side", en="[4] sums to 4.", hi="[4] ka sum 4.", final=True, vars={"answer": str(r).lower()}, cur=None)
DRY["optimal"] = {"input": "arr = [4, 3, 1], k = 4", "steps": t.steps()}
