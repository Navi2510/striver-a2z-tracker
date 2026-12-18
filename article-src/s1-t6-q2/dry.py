from dryhelp import step, arr
A = [10, 5, 10, 15, 10, 5]; n = len(A); s = []; vis = [0]*n
for i in range(n):
    if vis[i]:
        s.append(step(arrays=[arr(A, "arr", ptr={"i": i}, dim=[k for k in range(n) if vis[k]])], check=f"visited[{i}] ✅ skip", en="Already counted.", hi="Pehle hi gina ja chuka.", title=f"i = {i}")); continue
    c = 1; hits = []
    for j in range(i+1, n):
        if A[j] == A[i]: vis[j] = 1; c += 1; hits.append(j)
    s.append(step(arrays=[arr(A, "arr", ptr={"i": i}, hl=[i] + hits, dim=[k for k in range(n) if vis[k] and k not in hits])], vars={"count": c}, check=f"{A[i]} found at {[i] + hits}", en=f"{A[i]} appears {c} time(s); mark the others visited.", hi=f"{A[i]} {c} baar; baaki visited mark.", title=f"i = {i}"))
s.append(step(vars={"10": 3, "5": 2, "15": 1}, final=True, en="Result [[10, 3], [5, 2], [15, 1]].", hi="Result [[10, 3], [5, 2], [15, 1]]."))
o = []; f = {}
for i, x in enumerate(A):
    f[x] = f.get(x, 0) + 1
    o.append(step(A, ptr={"i": i}, hl=[i], vars={f"freq[{k}]": v for k, v in f.items()}, changed=[f"freq[{x}]"], check=f"freq[{x}]++", en=f"Count {x}.", hi=f"{x} gino.", title=f"i = {i}"))
o.append(step(vars={"10": 3, "5": 2, "15": 1}, final=True, en="Map in first-appearance order.", hi="Pehli appearance ke order me map."))
DRY = {"brute": {"input": "arr = [10, 5, 10, 15, 10, 5]", "steps": s}, "optimal": {"input": "arr = [10, 5, 10, 15, 10, 5]", "steps": o}}
