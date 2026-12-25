from dryhelp import mstep
G0 = [["A", "B"], ["C", "D"]]
o = [mstep(G0, hl=[(0, 0)], vars={"i": 0}, check="b[0][0] = A == word[0]", en="Start at A.", hi="A se start.", title="A"),
     mstep([["#", "B"], ["C", "D"]], ok=[(0, 0)], hl=[(0, 1)], vars={"i": 1}, check="mark A; neighbour (0,1) = B == word[1]", en="Matched B.", hi="B match.", title="B"),
     mstep([["#", "#"], ["C", "D"]], ok=[(0, 0), (0, 1)], hl=[(1, 1)], vars={"i": 2}, check="mark B; (0,0) is '#' → skip; (1,1) = D == word[2]", en="Matched D.", hi="D match.", title="D"),
     mstep([["#", "#"], ["C", "#"]], ok=[(0, 0), (0, 1), (1, 1)], vars={"i": 3}, check="i == 3 == len → true", en="All letters matched.", hi="Saare letters match.", title="done"),
     mstep(G0, ok=[(0, 0), (0, 1), (1, 1)], final=True, check="unmark on the way back", en="true (board restored).", hi="true (board restore).")]
DRY = {"optimal": {"input": 'board = [[A,B],[C,D]], word = "ABD"', "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

Bd = [["A", "B"], ["C", "D"]]; W = "ABD"
t = RT("dfs(i, r, c): node = r,c; label = letter matched; ✗ = mismatch / out of board")
def dfs(i, r, c, edge):
    if i == len(W):
        t.call("✓", edge=edge, lab="i=3")
        t.snap("i == len(word) → true", en="All letters matched.", hi="Saare letters match.", title="true", extra=[board(Bd, "board")], vars={"i": i})
        t.ret("true"); return True
    inside = 0 <= r < 2 and 0 <= c < 2
    t.call(f"{r},{c}" if inside else "out", edge=edge)
    if not inside or Bd[r][c] != W[i]:
        why = "outside the board" if not inside else f"board[{r}][{c}] = {Bd[r][c]} ≠ word[{i}] = {W[i]}"
        t.snap(f"dfs(i={i}, {r},{c}): {why} → false", en="Dead end.", hi="Dead end.", title="✗", extra=[board(Bd, "board", hl=[(r, c)] if inside else ())], vars={"i": i, "r": r, "c": c})
        t.ret("✗"); return False
    saved = Bd[r][c]; Bd[r][c] = "#"
    t.snap(f"dfs(i={i}, {r},{c}): matches '{W[i]}' → mark '#', try D, U, R, L", en="Match: mark visited, go 4 ways.", hi="Match: visited mark, 4 taraf.", title=f"match {W[i]}", extra=[board(Bd, "board", hl=[(r, c)])], vars={"i": i, "r": r, "c": c})
    found = False
    for dr, dc, nm in ((1, 0, "D"), (-1, 0, "U"), (0, 1, "R"), (0, -1, "L")):
        if dfs(i + 1, r + dr, c + dc, nm): found = True; break
    Bd[r][c] = saved
    t.snap(f"back at ({r},{c}): restore '{saved}' → return {str(found).lower()}", en="Unmark on the way back.", hi="Wapas aate unmark.", title=f"ret {str(found).lower()}", extra=[board(Bd, "board", hl=[(r, c)])], vars={"i": i, "r": r, "c": c})
    t.ret(saved + (" ✓" if found else " ✗")); return found
r = dfs(0, 0, 0, None)
t.snap("found from (0,0): A → B → D", en="true.", hi="true.", final=True, extra=[board(Bd, "board")], vars={"answer": str(r).lower()}, cur=None)
DRY["optimal"] = {"input": 'board = [[A,B],[C,D]], word = "ABD"', "steps": t.steps()}
