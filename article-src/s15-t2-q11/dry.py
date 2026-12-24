from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=['hit', 'hot', 'dot', 'lot', 'dog', 'log', 'cog'], edges=[['hit', 'hot'], ['hot', 'dot'], ['hot', 'lot'], ['dot', 'dog'], ['lot', 'log'], ['dot', 'lot'], ['dog', 'log'], ['dog', 'cog'], ['log', 'cog']], pos={'hit': (0, 1), 'hot': (1, 1), 'dot': (2, 0), 'lot': (2, 2), 'dog': (3, 0), 'log': (3, 2), 'cog': (4, 1)})

from collections import defaultdict
dct = set(["hot", "dot", "dog", "lot", "log", "cog"]); depth = {"hit": 1}; q = deque(["hit"]); steps = []
while q:
    w = q.popleft()
    for i in range(3):
        for ch in "abcdefghijklmnopqrstuvwxyz":
            nw = w[:i] + ch + w[i + 1:]
            if nw in dct: dct.remove(nw); depth[nw] = depth[w] + 1; q.append(nw)
steps.append(gcard(G, ok=list(depth), lab={k: f"d{v}" for k, v in depth.items()}, check="BFS: depth of every word", en="Label = level.", hi="Label = level.", title="levels"))
res = []
def back(w, path):
    if w == "hit": res.append(path[::-1]); steps.append(gcard(G, hl=path, lab={k: f"d{v}" for k, v in depth.items()}, pe=list(zip(path, path[1:])), check="reached begin → save " + " → ".join(path[::-1]), en="One shortest sequence.", hi="Ek shortest sequence.", title=f"path {len(res)}")); return
    for i in range(3):
        for ch in "abcdefghijklmnopqrstuvwxyz":
            nw = w[:i] + ch + w[i + 1:]
            if depth.get(nw) == depth[w] - 1:
                steps.append(gcard(G, hl=path + [nw], lab={k: f"d{v}" for k, v in depth.items()}, pe=list(zip(path + [nw], (path + [nw])[1:])), check=f"{w} (d{depth[w]}) → {nw} (d{depth[nw]})", en="Only one level up.", hi="Sirf ek level upar.", title=f"{w} → {nw}"))
                back(nw, path + [nw])
back("cog", ["cog"])
steps.append(gcard(G, ok=list(depth), vars={"answer": str(res)}, final=True, en="All shortest sequences.", hi="Saare shortest sequences."))
DRY = {"brute": {"input": "hit → cog", "steps": steps}, "optimal": {"input": "hit → cog", "steps": steps}}
