import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, 6, 7]; root = build(V)
from collections import deque
def run(mode):
    q = deque([root]); res = []; seen = []; steps = []; ltr = True
    while q:
        s = len(q); level = [None] * s; vals = []
        for i in range(s):
            n = q.popleft(); seen.append(n.val); vals.append(n.val)
            if mode == "opt": level[i if ltr else s - 1 - i] = n.val
            for c in (n.left, n.right):
                if c: q.append(c)
            if mode == "opt":
                steps.append(card(V, hl=n.val, ok=seen, arrays=[lst([x.val for x in q], "queue"), arr([x if x is not None else "_" for x in level], "level", hl=[i if ltr else s - 1 - i])], vars={"direction": "→" if ltr else "←", "i": i, "idx": i if ltr else s - 1 - i}, check=f"pop {n.val} → level[{i if ltr else s - 1 - i}]", en="Value goes straight to its slot.", hi="Value seedha apni jagah.", title=f"pop {n.val}"))
        if mode == "bru":
            level = vals[::-1] if len(res) % 2 else vals
            steps.append(card(V, hl=vals, ok=seen, arrays=[lst(vals, "bfs order"), lst(level, "written", ok=list(range(len(level))))], check=("odd level → reverse" if len(res) % 2 else "even level → keep"), en="Reverse every second level.", hi="Har dusra level ulta.", title=f"level {len(res)}"))
        res.append(level); ltr = not ltr
    steps.append(card(V, ok=seen, vars={"answer": str(res)}, final=True, en="Zigzag.", hi="Zigzag."))
    return steps
DRY = {"brute": {"input": "root = [1, 2, 3, 4, 5, 6, 7]", "steps": run("bru")}, "optimal": {"input": "root = [1, 2, 3, 4, 5, 6, 7]", "steps": run("opt")}}
