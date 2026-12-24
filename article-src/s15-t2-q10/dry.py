from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque
G = dict(nodes=['hit', 'hot', 'dot', 'lot', 'dog', 'log', 'cog'], edges=[['hit', 'hot'], ['hot', 'dot'], ['hot', 'lot'], ['dot', 'dog'], ['lot', 'log'], ['dot', 'lot'], ['dog', 'log'], ['dog', 'cog'], ['log', 'cog']], pos={'hit': (0, 1), 'hot': (1, 1), 'dot': (2, 0), 'lot': (2, 2), 'dog': (3, 0), 'log': (3, 2), 'cog': (4, 1)})

dct = set(["hot", "dot", "dog", "lot", "log", "cog"]); q = deque(["hit"]); lvl = {"hit": 1}; steps = [gcard(G, hl="hit", lab={"hit": "1"}, arrays=[lst(["hit"], "queue")], check="start: hit (1 word)", en="Label = words in sequence so far.", hi="Label = ab tak words.", title="start")]
par = []
while q:
    w = q.popleft()
    if w == "cog": break
    found = []
    for i in range(3):
        for ch in "abcdefghijklmnopqrstuvwxyz":
            nw = w[:i] + ch + w[i + 1:]
            if nw in dct: dct.remove(nw); q.append(nw); lvl[nw] = lvl[w] + 1; found.append(nw); par.append((w, nw))
    steps.append(gcard(G, hl=w, ok=list(lvl), lab={k: str(v) for k, v in lvl.items()}, pe=list(par), arrays=[lst(list(q), "queue")], check=f"pop {w}: one-letter neighbours in dict → {found}", en="Remove from dict when pushed.", hi="Push pe dict se hatao.", title=f"pop {w}"))
steps.append(gcard(G, hl="cog", ok=list(lvl), lab={k: str(v) for k, v in lvl.items()}, pe=par, vars={"answer": lvl["cog"]}, final=True, en="cog reached at level 5.", hi="cog level 5 pe."))
DRY = {"brute": {"input": 'hit → cog, list [hot, dot, dog, lot, log, cog]', "steps": steps}, "optimal": {"input": 'hit → cog, list [hot, dot, dog, lot, log, cog]', "steps": steps}}
