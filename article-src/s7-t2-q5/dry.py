from dryhelp import step, arr, rec
A = [1, 2, 1]; K = 2
b = []; c = 0
for m in range(1, 8):
    s = sum(A[i] for i in range(3) if m >> i & 1); c += s == K
    b.append(step(arrays=[arr(A, "arr", ok=[i for i in range(3) if m >> i & 1] if s == K else None, hl=None if s == K else [i for i in range(3) if m >> i & 1])], vars={"sum": s, "cnt": c}, changed=["cnt"] if s == K else None, check=f"mask {m}: sum {s}" + (" ✅" if s == K else ""), en="Check this subset.", hi="Ye subset check.", title=f"mask {m}"))
b.append(step(vars={"answer": c}, final=True, en="2 subsequences.", hi="2 subsequences."))
o = []
def go(i, s, st):
    if s > K:
        o.append(rec(st, vars={"sum": s}, check=f"sum {s} > 2 → return 0", en="Pruned.", hi="Prune.", title="prune")); return 0
    if i == 3:
        r = 1 if s == K else 0
        o.append(rec(st, vars={"sum": s, "returns": r}, check=f"end: sum {s} → {r}", en="Leaf.", hi="Leaf.", title=f"leaf {r}")); return r
    a = go(i + 1, s + A[i], st + [f"pick a[{i}]"]); bb = go(i + 1, s, st + [f"skip a[{i}]"])
    if i <= 1: o.append(rec(st or ["count(0)"], vars={"pick": a, "notPick": bb, "returns": a + bb}, changed=["returns"], check=f"{a} + {bb} = {a + bb}", en="Add the branches.", hi="Branches add.", title=f"combine i={i}"))
    return a + bb
tot = go(0, 0, [])
o.append(rec([], vars={"answer": tot}, final=True, en="Count = 2.", hi="Count = 2."))
DRY = {"brute": {"input": "arr = [1, 2, 1], k = 2", "steps": b}, "optimal": {"input": "arr = [1, 2, 1], k = 2", "steps": o}}
