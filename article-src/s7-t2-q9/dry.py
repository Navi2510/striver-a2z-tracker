from dryhelp import rec
A = [3, 1]
o = []; out = []
def go(i, s, st):
    if i == 2:
        out.append(s); o.append(rec(st, out=list(out), outname="sums", outok=[len(out) - 1], vars={"sum": s}, check=f"leaf → add {s}", en="Record the sum.", hi="Sum record.", title=f"leaf {s}")); return
    go(i + 1, s + A[i], st + [f"+{A[i]}"]); go(i + 1, s, st + [f"skip {A[i]}"])
go(0, 0, [])
o.append(rec([], out=sorted(out), outname="sorted", final=True, check="sort", en="[0, 1, 3, 4]", hi="[0, 1, 3, 4]"))
from dryhelp import step, arr
b = []
for m in range(4):
    s = sum(A[i] for i in range(2) if m >> i & 1)
    b.append(step(arrays=[arr(A, "arr", ok=[i for i in range(2) if m >> i & 1])], vars={"sum": s}, check=f"mask {m} → {s}", en="Sum the chosen.", hi="Chune hue ka sum.", title=f"mask {m}"))
b.append(step(arrays=[arr([0, 1, 3, 4], "sorted")], final=True, en="[0, 1, 3, 4]", hi="[0, 1, 3, 4]"))
DRY = {"brute": {"input": "arr = [3, 1]", "steps": b}, "optimal": {"input": "arr = [3, 1]", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

arr = [3, 1]; ans = []
t = RT("node = i; label = sum so far; +x = pick, ✗ = skip")
def go(i, s, edge):
    t.call(f"{i}", edge=edge, lab=f"s={s}")
    if i == len(arr):
        ans.append(s)
        t.snap(f"i = {i} == n → add sum {s}", en="Leaf: one subset sum.", hi="Leaf: ek subset sum.", title=f"sum {s}", arrays=[lst(ans, "ans", ok=[len(ans) - 1])], vars={"i": i, "sum": s})
        t.ret(); return
    t.snap(f"i = {i}: pick {arr[i]} → sum {s + arr[i]}", en="Pick.", hi="Pick.", title=f"pick {arr[i]}", arrays=[lst(ans, "ans")], vars={"i": i, "sum": s})
    go(i + 1, s + arr[i], f"+{arr[i]}")
    t.snap(f"back at i = {i}: skip {arr[i]} → sum stays {s}", en="Skip.", hi="Skip.", title=f"skip {arr[i]}", arrays=[lst(ans, "ans")], vars={"i": i, "sum": s})
    go(i + 1, s, "✗")
    t.ret()
go(0, 0, None)
t.snap("sort → [0, 1, 3, 4]", en="4 sums.", hi="4 sums.", final=True, arrays=[lst(sorted(ans), "sorted ans")], cur=None)
DRY["optimal"] = {"input": "arr = [3, 1]", "steps": t.steps()}
