from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

b = [list(r) for r in ["XXXX", "XOOX", "XXOX", "XOXX"]]; n, m = 4, 4; safe = []; steps = []
def D(r, c):
    if not (0 <= r < n and 0 <= c < m) or b[r][c] != "O" or (r, c) in safe: return
    safe.append((r, c)); D(r + 1, c); D(r - 1, c); D(r, c + 1); D(r, c - 1)
for i in range(n):
    for j in range(m):
        if (i in (0, n - 1) or j in (0, m - 1)) and b[i][j] == "O" and (i, j) not in safe:
            D(i, j); steps.append(grid(b, ok=list(safe), hl=[(i, j)], check=f"border 'O' at ({i},{j}) → DFS marks {safe}", en="Green = safe (reaches the border).", hi="Green = safe (border tak).", title=f"border ({i},{j})"))
flip = [(i, j) for i in range(n) for j in range(m) if b[i][j] == "O" and (i, j) not in safe]
steps.append(grid(b, ok=safe, hl=flip, check=f"unsafe 'O's {flip} → flip to X", en="These are surrounded.", hi="Ye ghire hue.", title="flip"))
for i, j in flip: b[i][j] = "X"
steps.append(grid(b, ok=safe, vars={"answer": str(["".join(r) for r in b])}, final=True, en="Done.", hi="Done."))
DRY = {"optimal": {"input": "board = [XXXX, XOOX, XXOX, XOXX]", "steps": steps}}
