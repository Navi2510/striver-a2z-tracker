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
