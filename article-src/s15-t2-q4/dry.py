from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

img = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]; old = 1; col = 2; steps = []; done = []
def D(r, c):
    if not (0 <= r < 3 and 0 <= c < 3) or img[r][c] != old: return
    img[r][c] = col; done.append((r, c))
    steps.append(grid([x[:] for x in img], hl=[(r, c)], ok=done[:-1], check=f"({r},{c}) had colour {old} → paint {col}", en="Spread 4 ways.", hi="4 taraf failao.", title=f"paint ({r},{c})"))
    D(r + 1, c); D(r - 1, c); D(r, c + 1); D(r, c - 1)
D(1, 1)
steps.append(grid(img, ok=done, vars={"answer": str(img)}, final=True, en="(2,2) is not connected.", hi="(2,2) juda nahi."))
DRY = {"brute": {"input": "image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, color = 2", "steps": steps}, "optimal": {"input": "image = [[1,1,1],[1,1,0],[1,0,1]], sr = 1, sc = 1, color = 2", "steps": steps}}
