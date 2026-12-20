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
