from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

ZW = "\u200b"
def subseq_tree(A):
    nodes, edges, pos, lab = [], [], {}, {}
    leaf = [0]; order = []
    def go(i, ds, uid):
        nid = f"{i}" + ZW * uid[0]; uid[0] += 1
        nodes.append(nid); lab[nid] = "{" + ",".join(map(str, ds)) + "}"
        if i == len(A):
            pos[nid] = (leaf[0], i); leaf[0] += 1; return nid
        a = go(i + 1, ds + [A[i]], uid); edges.append([nid, a, f"+{A[i]}"])
        b = go(i + 1, ds, uid); edges.append([nid, b, "✗"])
        pos[nid] = ((pos[a][0] + pos[b][0]) / 2, i); return nid
    go(0, [], [0])
    return nodes, edges, pos, lab

A = [3, 1, 2]
N, E, P, L = subseq_tree(A)
G = dict(nodes=N, edges=E, pos=P)
ids = {}
it = iter(N)
steps = []; seen = []; ans = []; path = []
def go(i, ds):
    nid = next(it); seen.append(nid); path.append(nid)
    pe = list(zip(path, path[1:]))
    lab = {x: L[x] for x in seen}
    if i == len(A):
        ans.append("[" + ",".join(map(str, ds)) + "]")
        steps.append(gcard(G, hl=nid, ok=[x for x in seen if x != nid], dim=[x for x in N if x not in seen], lab=lab, pe=pe, arrays=[lst(ds or ["∅"], "ds"), lst(ans, "printed", ok=[len(ans) - 1])], vars={"ind": i}, check=f"ind = {i} == n → print {ans[-1]}, return", en="Leaf = one subsequence.", hi="Leaf = ek subsequence.", title=f"print {ans[-1]}"))
        path.pop(); return
    steps.append(gcard(G, hl=nid, ok=[x for x in seen if x != nid], dim=[x for x in N if x not in seen], lab=lab, pe=pe, arrays=[lst(ds or ["∅"], "ds"), lst(ans or ["∅"], "printed")], vars={"ind": i}, check=f"f({i}, {{{','.join(map(str, ds))}}}): pick {A[i]} → ds.add({A[i]}), call f({i + 1})", en="Case 2: pick first.", hi="Case 2: pehle pick.", title=f"f({i}) pick"))
    go(i + 1, ds + [A[i]])
    steps.append(gcard(G, hl=nid, ok=[x for x in seen if x != nid], dim=[x for x in N if x not in seen], lab={x: L[x] for x in seen}, pe=list(zip(path, path[1:])), arrays=[lst(ds or ["∅"], "ds (after remove)"), lst(ans, "printed")], vars={"ind": i}, check=f"back in f({i}): ds.remove({A[i]}) → ds = {{{','.join(map(str, ds))}}}, now NOT pick → call f({i + 1})", en="Case 3: undo, then skip.", hi="Case 3: undo, phir skip.", title=f"f({i}) not pick"))
    go(i + 1, ds)
    path.pop()
go(0, [])
steps.append(gcard(G, ok=N, lab=L, arrays=[lst(ans, "printed")], vars={"count": len(ans)}, final=True, en="All 8 = 2³ subsequences, pick-first order.", hi="Saare 8 = 2³ subsequences, pick-first order."))
for _s in steps: _s["wide"] = True
DRY = {"optimal": {"input": "arr = [3, 1, 2]", "steps": steps}}
