from dryhelp import mstep
M = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]; n = m = 5; t = 5
o = []; r, c = 0, m - 1; removed = []
while r < n and c >= 0:
    v = M[r][c]
    if v == t:
        o.append(mstep(M, ok=[(r, c)], dim=removed, check=f"{v} == 5 ✅", en="Found.", hi="Mil gaya.", title=f"({r}, {c})")); break
    if v < t:
        o.append(mstep(M, hl=[(r, c)], dim=removed, vars={"row": f"{r} → {r+1}"}, changed=["row"], check=f"{v} < 5 → whole row {r} is smaller → row++", en="Drop the row.", hi="Row hatao.", title=f"({r}, {c})"))
        removed += [(r, j) for j in range(m)]; r += 1
    else:
        o.append(mstep(M, hl=[(r, c)], dim=removed, vars={"col": f"{c} → {c-1}"}, changed=["col"], check=f"{v} > 5 → whole column {c} below is bigger → col--", en="Drop the column.", hi="Column hatao.", title=f"({r}, {c})"))
        removed += [(i, c) for i in range(n)]; c -= 1
o.append(mstep(M, ok=[(1, 1)], vars={"answer": "true"}, final=True, en="4 steps instead of 25 cells.", hi="25 cells ki jagah 4 steps."))
bt = []
for i in range(n):
    hit = t in M[i]
    bt.append(mstep(M, hl=[(i, j) for j in range(m)], ok=[(i, M[i].index(t))] if hit else None, dim=[(x, j) for x in range(n) for j in range(m) if x != i], check=f"binary search row {i}: " + ("found ✅" if hit else "not here"), en="One binary search per row.", hi="Har row ek binary search.", title=f"row {i}"))
    if hit: break
bt.append(mstep(M, ok=[(1, 1)], vars={"answer": "true"}, final=True, en="Found in row 1.", hi="Row 1 me mila."))
b = []
for i in range(2):
    for j in range(m):
        hit = M[i][j] == t
        b.append(mstep(M, ok=[(i, j)] if hit else None, hl=None if hit else [(i, j)], check=f"{M[i][j]}" + (" == 5 ✅" if hit else ""), en="Next cell.", hi="Agla cell.", title=f"({i}, {j})"))
        if hit: break
    if hit: break
b.append(mstep(M, ok=[(1, 1)], vars={"answer": "true"}, final=True, en="Found after 7 cells.", hi="7 cells ke baad mila."))
I = "matrix = 5×5 (above), target = 5"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": bt}, "optimal": {"input": I, "steps": o}}
