from dryhelp import mstep
def B_(qs):
    g = [["." for _ in range(4)] for _ in range(4)]
    for r, c in qs: g[r][c] = "Q"
    return g
o = [mstep(B_([(0, 0)]), ok=[(0, 0)], check="col 0: row 0 safe → place", en="First queen.", hi="Pehli queen.", title="col 0"),
     mstep(B_([(0, 0), (2, 1)]), ok=[(2, 1)], dim=[(0, 1), (1, 1)], check="col 1: rows 0,1 attacked; row 2 safe", en="Second queen.", hi="Doosri queen.", title="col 1"),
     mstep(B_([(0, 0), (2, 1)]), hl=[(0, 2), (1, 2), (2, 2), (3, 2)], check="col 2: every row attacked → backtrack", en="Dead end.", hi="Dead end.", title="col 2 ✂"),
     mstep(B_([(0, 0), (3, 1)]), ok=[(3, 1)], check="col 1: move queen to row 3", en="Try the next row.", hi="Agli row try.", title="col 1 again"),
     mstep(B_([(0, 0), (3, 1), (1, 2)]), ok=[(1, 2)], hl=[(0, 3), (1, 3), (2, 3), (3, 3)], check="col 2: row 1; col 3: all attacked → backtrack… row 0 fails entirely", en="Queen at (0,0) can't work.", hi="(0,0) wali queen nahi chalegi.", title="dead end"),
     mstep(B_([(1, 0), (3, 1), (0, 2), (2, 3)]), ok=[(1, 0), (3, 1), (0, 2), (2, 3)], check="start at row 1: (1,0),(3,1),(0,2),(2,3)", en="First solution.", hi="Pehla solution.", title="solution 1"),
     mstep(B_([(2, 0), (0, 1), (3, 2), (1, 3)]), ok=[(2, 0), (0, 1), (3, 2), (1, 3)], final=True, check="mirror: (2,0),(0,1),(3,2),(1,3)", en="2 solutions for n = 4.", hi="n = 4 ke 2 solutions.")]
from dryhelp import step, arr
h = [step(arrays=[arr([0] * 4, "rowUsed"), arr([0] * 7, "lowerDiag (r+c)"), arr([0] * 7, "upperDiag (3+c−r)")], check="all free", en="Flags start empty.", hi="Flags khali.", title="start"),
     step(arrays=[arr([0, 1, 0, 0], "rowUsed", ok=[1]), arr([0, 1, 0, 0, 0, 0, 0], "lowerDiag (r+c)", ok=[1]), arr([0, 0, 1, 0, 0, 0, 0], "upperDiag (3+c−r)", ok=[2])], check="place (1,0): row 1, r+c = 1, 3+0−1 = 2", en="Three flags set.", hi="Teen flags set.", title="(1,0)"),
     step(arrays=[arr([0, 1, 0, 1], "rowUsed", ok=[3]), arr([0, 1, 0, 0, 1, 0, 0], "lowerDiag (r+c)", ok=[4]), arr([0, 1, 1, 0, 0, 0, 0], "upperDiag (3+c−r)", ok=[1])], check="(0,1): row 0 free but 3+1−0 = 4? free; r+c = 1 USED → skip. (3,1): row 3, r+c 4, 3+1−3 = 1 → place", en="O(1) checks.", hi="O(1) checks.", title="(3,1)"),
     step(arrays=[arr([1, 1, 0, 1], "rowUsed"), arr([0, 1, 1, 0, 1, 1, 0], "lowerDiag (r+c)"), arr([0, 1, 1, 0, 0, 1, 0], "upperDiag (3+c−r)")], check="(0,2) then (2,3) fit → solution", en="Same solutions as before.", hi="Pehle jaise hi solutions.", title="filled"),
     step(final=True, vars={"solutions": 2}, en="2 boards.", hi="2 boards.")]
DRY = {"brute": {"input": "n = 4", "steps": o}, "optimal": {"input": "n = 4", "steps": h}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"
MODE = "brute"

n = 4; Bq = [["."] * n for _ in range(n)]; sols = []
rowU = [False] * n; low = [False] * (2 * n - 1); up = [False] * (2 * n - 1)
t = RT("node rK = queen placed in row K of the next column; label = (row,col); ✓ = solution", spread=0.9)
def safe(r, c):
    if MODE == "optimal": return not rowU[r] and not low[r + c] and not up[n - 1 + c - r]
    for cc in range(c):
        if Bq[r][cc] == "Q": return False
    rr, cc = r - 1, c - 1
    while rr >= 0 and cc >= 0:
        if Bq[rr][cc] == "Q": return False
        rr -= 1; cc -= 1
    rr, cc = r + 1, c - 1
    while rr < n and cc >= 0:
        if Bq[rr][cc] == "Q": return False
        rr += 1; cc -= 1
    return True
def V():
    v = {}
    if MODE == "optimal": v = {"rowUsed": "".join("1" if x else "0" for x in rowU), "lowerDiag": "".join("1" if x else "0" for x in low), "upperDiag": "".join("1" if x else "0" for x in up)}
    return v
def go(c, text, lab):
    t.call(text, lab=lab); k0 = len(sols)
    if c == n:
        sols.append(["".join(r) for r in Bq])
        t.label("✓ " + lab)
        t.snap(f"col = {n} → board complete, save solution {len(sols)}", en="All 4 queens placed.", hi="Chaaron queens lag gayi.", title=f"solution {len(sols)}", extra=[board(Bq, "board")], vars={"col": c, **V()})
        t.ret(); return
    bad = []
    for r in range(n):
        if safe(r, c):
            if bad:
                t.snap(f"col {c}: rows {bad} are attacked → skipped", en="Not safe rows.", hi="Unsafe rows.", title=f"skip col {c}", extra=[board(Bq, "board", hl=[(b, c) for b in bad])], vars={"col": c, **V()})
                bad = []
            Bq[r][c] = "Q"; rowU[r] = low[r + c] = up[n - 1 + c - r] = True
            t.snap(f"col {c}, row {r}: safe → place Q, call col {c + 1}", en="Place and recurse.", hi="Rakho aur recursion.", title=f"Q at ({r},{c})", extra=[board(Bq, "board", hl=[(r, c)])], vars={"col": c, "row": r, **V()})
            go(c + 1, f"r{r}", f"({r},{c})")
            Bq[r][c] = "."; rowU[r] = low[r + c] = up[n - 1 + c - r] = False
        else:
            bad.append(r)
    t.snap(f"col {c}: " + (f"rows {bad} attacked; " if bad else "") + "all rows tried → backtrack (remove the queen of col " + str(c - 1) + ")" if c else "col 0: all rows tried → done", en="Dead end / done here.", hi="Yahan khatam.", title=f"back from col {c}", extra=[board(Bq, "board", hl=[(b, c) for b in bad])], vars={"col": c, **V()})
    t.ret(lab if len(sols) > k0 else ("✗ " + lab if lab else ""))
go(0, "·", "")
t.snap("2 solutions for n = 4", en="Done.", hi="Done.", final=True, extra=[board(list(map(list, sols[0])), "solution 1"), board(list(map(list, sols[1])), "solution 2")], cur=None)
DRY["brute"] = {"input": "n = 4", "steps": t.steps()}
MODE = "optimal"

n = 4; Bq = [["."] * n for _ in range(n)]; sols = []
rowU = [False] * n; low = [False] * (2 * n - 1); up = [False] * (2 * n - 1)
t = RT("node rK = queen placed in row K of the next column; label = (row,col); ✓ = solution", spread=0.9)
def safe(r, c):
    if MODE == "optimal": return not rowU[r] and not low[r + c] and not up[n - 1 + c - r]
    for cc in range(c):
        if Bq[r][cc] == "Q": return False
    rr, cc = r - 1, c - 1
    while rr >= 0 and cc >= 0:
        if Bq[rr][cc] == "Q": return False
        rr -= 1; cc -= 1
    rr, cc = r + 1, c - 1
    while rr < n and cc >= 0:
        if Bq[rr][cc] == "Q": return False
        rr += 1; cc -= 1
    return True
def V():
    v = {}
    if MODE == "optimal": v = {"rowUsed": "".join("1" if x else "0" for x in rowU), "lowerDiag": "".join("1" if x else "0" for x in low), "upperDiag": "".join("1" if x else "0" for x in up)}
    return v
def go(c, text, lab):
    t.call(text, lab=lab); k0 = len(sols)
    if c == n:
        sols.append(["".join(r) for r in Bq])
        t.label("✓ " + lab)
        t.snap(f"col = {n} → board complete, save solution {len(sols)}", en="All 4 queens placed.", hi="Chaaron queens lag gayi.", title=f"solution {len(sols)}", extra=[board(Bq, "board")], vars={"col": c, **V()})
        t.ret(); return
    bad = []
    for r in range(n):
        if safe(r, c):
            if bad:
                t.snap(f"col {c}: rows {bad} are attacked → skipped", en="Not safe rows.", hi="Unsafe rows.", title=f"skip col {c}", extra=[board(Bq, "board", hl=[(b, c) for b in bad])], vars={"col": c, **V()})
                bad = []
            Bq[r][c] = "Q"; rowU[r] = low[r + c] = up[n - 1 + c - r] = True
            t.snap(f"col {c}, row {r}: safe → place Q, call col {c + 1}", en="Place and recurse.", hi="Rakho aur recursion.", title=f"Q at ({r},{c})", extra=[board(Bq, "board", hl=[(r, c)])], vars={"col": c, "row": r, **V()})
            go(c + 1, f"r{r}", f"({r},{c})")
            Bq[r][c] = "."; rowU[r] = low[r + c] = up[n - 1 + c - r] = False
        else:
            bad.append(r)
    t.snap(f"col {c}: " + (f"rows {bad} attacked; " if bad else "") + "all rows tried → backtrack (remove the queen of col " + str(c - 1) + ")" if c else "col 0: all rows tried → done", en="Dead end / done here.", hi="Yahan khatam.", title=f"back from col {c}", extra=[board(Bq, "board", hl=[(b, c) for b in bad])], vars={"col": c, **V()})
    t.ret(lab if len(sols) > k0 else ("✗ " + lab if lab else ""))
go(0, "·", "")
t.snap("2 solutions for n = 4", en="Done.", hi="Done.", final=True, extra=[board(list(map(list, sols[0])), "solution 1"), board(list(map(list, sols[1])), "solution 2")], cur=None)
DRY["optimal"] = {"input": "n = 4 (hash arrays)", "steps": t.steps()}
