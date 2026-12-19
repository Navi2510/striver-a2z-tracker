from dryhelp import mstep, step
M = [[0, 0, 0, 1], [0, 1, 1, 1], [0, 0, 1, 1]]; n, m = 3, 4
b = []; best, idx = 0, -1
for i in range(n):
    c = sum(M[i])
    if c > best: best, idx = c, i
    b.append(mstep(M, hl=[(i, j) for j in range(m)], vars={"cnt": c, "best": best, "index": idx}, check=f"row {i} has {c} ones", en="Count the row.", hi="Row gino.", title=f"row {i}"))
b.append(mstep(M, ok=[(1, j) for j in range(1, 4)], vars={"answer": 1}, final=True, en="Row 1.", hi="Row 1."))
o = []; best, idx = 0, -1
for i in range(n):
    lb = next((j for j in range(m) if M[i][j] >= 1), m); c = m - lb
    if c > best: best, idx = c, i
    o.append(mstep(M, ok=[(i, j) for j in range(lb, m)], dim=[(r, j) for r in range(n) for j in range(m) if r != i], vars={"lowerBound": lb, "cnt": f"{m} - {lb} = {c}", "index": idx}, check=f"first 1 of row {i} at {lb}", en="Binary search the first 1.", hi="Pehla 1 binary search se.", title=f"row {i}"))
o.append(mstep(M, ok=[(1, j) for j in range(1, 4)], vars={"answer": 1}, final=True, en="Row 1 has 3 ones.", hi="Row 1 me 3 ones."))
s = []; col, idx = m - 1, -1
for i in range(n):
    start = col
    while col >= 0 and M[i][col] == 1: col -= 1; idx = i
    s.append(mstep(M, hl=[(i, max(col, 0))], ok=[(i, j) for j in range(col + 1, start + 1)], vars={"col": f"{start} → {col}", "index": idx}, changed=["col"] if col != start else None, check=(f"walked left over {start - col} ones" if col != start else f"mat[{i}][{col}] = 0 → stay"), en="Left on 1s, then go down.", hi="1 pe left, phir neeche.", title=f"row {i}"))
s.append(mstep(M, ok=[(1, j) for j in range(1, 4)], vars={"answer": idx}, final=True, en="Answer 1.", hi="Answer 1."))
I = "mat = [[0,0,0,1],[0,1,1,1],[0,0,1,1]]"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}, "staircase": {"input": I, "steps": s}}
