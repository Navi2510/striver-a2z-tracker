from dryhelp import mstep
M = [[1,1,1,1],[1,0,1,1],[1,1,0,1],[0,1,1,1]]; n = m = 4
Z = [(i, j) for i in range(n) for j in range(m) if M[i][j] == 0]
b = [mstep(M, hl=Z, en="Original zeros at (1,1), (2,2), (3,0) — read from a copy.", hi="Original zeros (1,1), (2,2), (3,0) pe — copy se padhenge.", title="copy")]
cur = [r[:] for r in M]
for (i, j) in Z:
    for c in range(m): cur[i][c] = 0
    for r in range(n): cur[r][j] = 0
    b.append(mstep(cur, hl=[(i, c) for c in range(m)] + [(r, j) for r in range(n)], check=f"copy[{i}][{j}] == 0 → zero row {i}, column {j}", en=f"Row {i} and column {j} become 0.", hi=f"Row {i} aur column {j} zero.", title=f"zero at ({i},{j})"))
b.append(mstep(cur, ok=[(i, j) for i in range(n) for j in range(m)], final=True, en="Done.", hi="Ho gaya."))
row = [i for i in range(n) if any(M[i][j] == 0 for j in range(m))]; col = [j for j in range(m) if any(M[i][j] == 0 for i in range(n))]
bt = [mstep(M, hl=Z, vars={"row[]": str([1 if i in row else 0 for i in range(n)]), "col[]": str([1 if j in col else 0 for j in range(m)])}, changed=["row[]", "col[]"], check="pass 1: mark rows/cols of each 0", en="Rows 1, 2, 3 and columns 0, 1, 2 are marked.", hi="Rows 1, 2, 3 aur columns 0, 1, 2 marked.", title="pass 1"),
      mstep([[0 if (i in row or j in col) else M[i][j] for j in range(m)] for i in range(n)], hl=[(i, j) for i in range(n) for j in range(m) if i in row or j in col], check="pass 2: row[i] || col[j] → 0", en="Zero every marked cell.", hi="Har marked cell zero.", title="pass 2")]
bt.append(mstep(bt[-1]["mat"]["vals"], final=True, en="Done.", hi="Ho gaya."))
a = [r[:] for r in M]; col0 = 1
for i in range(n):
    for j in range(m):
        if a[i][j] == 0:
            a[i][0] = 0
            if j != 0: a[0][j] = 0
            else: col0 = 0
o = [mstep(a, hl=[(i, 0) for i in range(n) if a[i][0] == 0] + [(0, j) for j in range(1, m) if a[0][j] == 0], vars={"col0": col0}, changed=["col0"], check="step 1: markers written into row 0 / column 0", en="Row markers in column 0, column markers in row 0; column 0's own flag in col0.", hi="Row markers column 0 me, column markers row 0 me; column 0 ka flag col0 me.", title="1. mark")]
for i in range(1, n):
    for j in range(1, m):
        if a[i][0] == 0 or a[0][j] == 0: a[i][j] = 0
o.append(mstep(a, hl=[(i, j) for i in range(1, n) for j in range(1, m) if a[i][j] == 0], vars={"col0": col0}, check="step 2: inner cells from markers", en="Fill (1..3, 1..3).", hi="(1..3, 1..3) bharo.", title="2. inner"))
if a[0][0] == 0:
    for j in range(m): a[0][j] = 0
o.append(mstep(a, hl=[(0, j) for j in range(m)], vars={"col0": col0}, check=f"step 3: matrix[0][0] = {a[0][0]}", en=("matrix[0][0] is 0 → zero row 0." if a[0][0] == 0 else "matrix[0][0] isn't 0 → row 0 keeps its non-marked values."), hi=("matrix[0][0] 0 → row 0 zero." if a[0][0] == 0 else "matrix[0][0] 0 nahi → row 0 ke non-marked values bache."), title="3. row 0"))
if col0 == 0:
    for i in range(n): a[i][0] = 0
o.append(mstep(a, hl=[(i, 0) for i in range(n)], vars={"col0": col0}, check="col0 == 0 → zero column 0", en="Finally column 0.", hi="End me column 0.", title="4. column 0"))
o.append(mstep(a, final=True, en="Same result, O(1) extra space.", hi="Wahi result, O(1) extra space."))
I = "matrix = [[1,1,1,1],[1,0,1,1],[1,1,0,1],[0,1,1,1]]"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": bt}, "optimal": {"input": I, "steps": o}}
