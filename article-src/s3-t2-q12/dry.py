from dryhelp import mstep
M = [[1,2,3],[4,5,6],[7,8,9]]; n = 3
ans = [[0]*3 for _ in range(3)]; b = []
for i in range(3):
    for j in range(3): ans[j][n-1-i] = M[i][j]
    b.append(mstep([r[:] for r in ans], hl=[(j, n-1-i) for j in range(3)], check=f"row {i} {M[i]} → column {n-1-i}", en=f"Row {i} goes to column {n-1-i}.", hi=f"Row {i} column {n-1-i} me.", title=f"row {i}"))
b.append(mstep(ans, final=True, en="Copy back.", hi="Wapas copy."))
a = [r[:] for r in M]; o = [mstep(a, hl=[(0,0),(1,1),(2,2)], en="Diagonal stays; swap across it.", hi="Diagonal wahin; uske across swap.", title="start")]
for i in range(3):
    for j in range(i+1, 3):
        a[i][j], a[j][i] = a[j][i], a[i][j]
        o.append(mstep([r[:] for r in a], hl=[(i,j),(j,i)], check=f"swap ({i},{j}) ↔ ({j},{i})", en="Transpose step.", hi="Transpose step.", title=f"transpose {i},{j}"))
for i in range(3):
    a[i].reverse()
    o.append(mstep([r[:] for r in a], hl=[(i,c) for c in range(3)], check=f"reverse row {i}", en=f"Row {i} → {a[i]}.", hi=f"Row {i} → {a[i]}.", title=f"reverse {i}"))
o.append(mstep(a, final=True, en="Rotated 90° clockwise.", hi="90° clockwise rotate."))
DRY = {"brute": {"input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]", "steps": b}, "optimal": {"input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]", "steps": o}}
