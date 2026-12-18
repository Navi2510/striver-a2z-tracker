from dryhelp import mstep
M = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]; n, m = 3, 4
t, b_, l, r = 0, 2, 0, 3; out = []; seen = []; o = []
def card(cells, chk, en, hi, title):
    if not cells: return
    o.append(mstep(M, hl=cells, ok=[c for c in seen if c not in cells], vars={"top": t, "bottom": b_, "left": l, "right": r, "out": str(out)}, changed=["out"], check=chk, en=en, hi=hi, title=title))
while t <= b_ and l <= r:
    cells = [(t, j) for j in range(l, r + 1)]; out += [M[i][j] for i, j in cells]; seen += cells; t += 1
    card(cells, "→ top row, top++", "Top row left to right.", "Top row left se right.", "→")
    cells = [(i, r) for i in range(t, b_ + 1)]; out += [M[i][j] for i, j in cells]; seen += cells; r -= 1
    card(cells, "↓ right column, right--", "Right column downwards.", "Right column neeche.", "↓")
    if t <= b_:
        cells = [(b_, j) for j in range(r, l - 1, -1)]; out += [M[i][j] for i, j in cells]; seen += cells; b_ -= 1
        card(cells, "← bottom row, bottom--", "Bottom row right to left.", "Bottom row right se left.", "←")
    if l <= r:
        cells = [(i, l) for i in range(b_, t - 1, -1)]; out += [M[i][j] for i, j in cells]; seen += cells; l += 1
        card(cells, "↑ left column, left++", "Left column upwards.", "Left column upar.", "↑")
o.append(mstep(M, ok=seen, vars={"answer": str(out)}, final=True, en="All 12 visited.", hi="Saare 12 visit."))
DRY = {"optimal": {"input": "matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]", "steps": o}}
