from dryhelp import mstep
G0 = [["5", "3", "."], ["6", ".", "."], [".", "9", "8"]]
o = [mstep(G0, hl=[(0, 2)], check="first empty cell (0,2) in the top-left box", en="Top-left 3×3 box of the real puzzle.", hi="Real puzzle ka top-left 3×3 box.", title="find"),
     mstep([["5", "3", "1"], ["6", ".", "."], [".", "9", "8"]], hl=[(0, 2)], check="try 1: row {5,3,7}, column {8}, box {5,3,6,9,8} → valid, place, recurse", en="Valid now — but maybe wrong later.", hi="Abhi valid — par baad me galat ho sakta.", title="try 1"),
     mstep(G0, hl=[(0, 2)], check="deeper cells hit a dead end → erase 1; 2 also fails later", en="Backtrack to this cell.", hi="Is cell pe backtrack.", title="undo"),
     mstep([["5", "3", "4"], ["6", ".", "."], [".", "9", "8"]], ok=[(0, 2)], check="try 4 (3 is in the row) → rest of the board succeeds", en="The right digit.", hi="Sahi digit.", title="place 4"),
     mstep([["5", "3", "4"], ["6", "7", "2"], ["1", "9", "8"]], ok=[(1, 1), (1, 2), (2, 0)], check="later cells filled the same way", en="Box complete.", hi="Box complete.", title="fill"),
     mstep([["5", "3", "4"], ["6", "7", "2"], ["1", "9", "8"]], final=True, check="whenever a cell has no valid digit → erase and backtrack", en="Recursion returns true once no '.' is left.", hi="Koi '.' na bache to recursion true return.")]
DRY = {"optimal": {"input": "top-left box of LeetCode example 1", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

G = [["5", "3", "."], ["6", ".", "."], [".", "9", "8"]]
used = set("5369 8".replace(" ", ""))
cells = [(r, c) for r in range(3) for c in range(3) if G[r][c] == "."]
t = RT("one 3×3 box only (box rule): node = digit tried in the next empty cell; ✗ = already in box", spread=0.55)
def valid(d): return all(d != x for row in G for x in row)
def solve(k, edge):
    if k == len(cells):
        t.call("✓", edge=edge)
        t.snap("no empty cell left → true", en="Box solved.", hi="Box solve.", title="true", extra=[board(G, "box")])
        t.ret("T"); return True
    r, c = cells[k]
    t.call(f"{r},{c}", edge=edge)
    t.snap(f"first empty cell ({r},{c}): try digits 1..9", en="Find the next '.'.", hi="Agla '.' dhoondo.", title=f"cell {r},{c}", extra=[board(G, "box", hl=[(r, c)])], vars={"r": r, "c": c})
    for d in "123456789":
        if not valid(d):
            continue
        G[r][c] = d
        t.snap(f"({r},{c}) = {d}: valid → recurse", en="Place and go on.", hi="Rakho aur aage.", title=f"{d} at {r},{c}", extra=[board(G, "box", hl=[(r, c)])], vars={"r": r, "c": c, "d": d})
        if solve(k + 1, d):
            t.ret("T"); return True
        G[r][c] = "."
    t.ret("F"); return False
solve(0, None)
t.snap("first valid digit at every cell worked here (no backtrack needed in this box)", en="Box filled 1,2,4,7.", hi="Box 1,2,4,7 se bhara.", final=True, extra=[board(G, "box")], cur=None)
DRY["optimal"] = {"input": "a 3×3 box with 4 empty cells (box rule only)", "steps": t.steps()}
