from dryhelp import mstep
M = [[1, 1], [1, 1]]
o = [mstep(M, hl=[(0, 0)], vars={"path": '""'}, check="start (0,0), mark", en="Try D first.", hi="Pehle D.", title="start"),
     mstep(M, ok=[(0, 0)], hl=[(1, 0)], vars={"path": '"D"'}, check="D → (1,0); L out; R → (1,1)", en="Down, then right.", hi="Neeche, phir right.", title="D"),
     mstep(M, ok=[(0, 0), (1, 0), (1, 1)], vars={"path": '"DR"', "ans": "[DR]"}, check="(1,1) reached → save DR", en="First path.", hi="Pehla path.", title="DR"),
     mstep(M, ok=[(0, 0)], hl=[(0, 1)], vars={"path": '"R"'}, check="back at (0,0): L out, R → (0,1)", en="Unmarked (1,0) on the way back.", hi="Wapas aate (1,0) unmark.", title="R"),
     mstep(M, ok=[(0, 0), (0, 1), (1, 1)], vars={"path": '"RD"', "ans": "[DR, RD]"}, check="D → (1,1) → save RD", en="Second path.", hi="Doosra path.", title="RD"),
     mstep(M, final=True, vars={"answer": "[DR, RD]"}, en="Sorted because D < R.", hi="Sorted kyunki D < R.")]
DRY = {"brute": {"input": "[[1,1],[1,1]]", "steps": o}, "optimal": {"input": "[[1,1],[1,1]]", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

M = [[1, 1], [1, 1]]; n = 2; vis = [[False] * n for _ in range(n)]; ans = []
t = RT("node = cell r,c; edge = move letter (D, L, R, U)")
def go(r, c, path, edge):
    t.call(f"{r},{c}", edge=edge, lab=path or "")
    def bd(): return board([["v" if vis[i][j] else str(M[i][j]) for j in range(n)] for i in range(n)], "maze (v = visited)", hl=[(r, c)])
    if r == n - 1 and c == n - 1:
        ans.append(path)
        t.snap(f"reached ({r},{c}) → save '{path}'", en="Destination.", hi="Destination.", title=f"save {path}", extra=[bd()], arrays=[lst(ans, "ans", ok=[len(ans) - 1])], vars={"r": r, "c": c, "path": path})
        t.ret("✓"); return
    vis[r][c] = True
    t.snap(f"at ({r},{c}), path '{path or '∅'}': mark visited, try D, L, R, U", en="Try 4 directions in lexicographic order.", hi="4 directions lexicographic order me.", title=f"at {r},{c}", extra=[bd()], arrays=[lst(ans, "ans")], vars={"r": r, "c": c, "path": path or "∅"})
    for dr, dc, ch in ((1, 0, "D"), (0, -1, "L"), (0, 1, "R"), (-1, 0, "U")):
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < n and not vis[nr][nc] and M[nr][nc] == 1:
            go(nr, nc, path + ch, ch)
    vis[r][c] = False
    t.snap(f"done at ({r},{c}): unmark visited, return", en="Backtrack.", hi="Backtrack.", title=f"leave {r},{c}", extra=[bd()], arrays=[lst(ans, "ans")], vars={"r": r, "c": c})
    t.ret()
go(0, 0, "", None)
t.snap("paths in sorted order", en="DR and RD.", hi="DR aur RD.", final=True, arrays=[lst(ans, "ans")], cur=None)
steps = t.steps()
DRY["brute"] = {"input": "[[1,1],[1,1]] (four if-blocks)", "steps": steps}
DRY["optimal"] = {"input": "[[1,1],[1,1]] (direction arrays)", "steps": steps}
