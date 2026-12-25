from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

N = ['·', '123', '12', '132', '13', '1', '213', '21', '231', '23', '2', '312', '31', '321', '32', '3']; E = [['12', '123', '+3'], ['1', '12', '+2'], ['13', '132', '+2'], ['1', '13', '+3'], ['·', '1', '+1'], ['21', '213', '+3'], ['2', '21', '+1'], ['23', '231', '+1'], ['2', '23', '+3'], ['·', '2', '+2'], ['31', '312', '+2'], ['3', '31', '+1'], ['32', '321', '+1'], ['3', '32', '+2'], ['·', '3', '+3']]; P = {k: tuple(v) for k, v in {'123': (0.0, 3), '12': (0.0, 2), '132': (0.8, 3), '13': (0.8, 2), '1': (0.4, 1), '213': (1.6, 3), '21': (1.6, 2), '231': (2.4000000000000004, 3), '23': (2.4000000000000004, 2), '2': (2.0, 1), '312': (3.2, 3), '31': (3.2, 2), '321': (4.0, 3), '32': (4.0, 2), '3': (3.6, 1), '·': (2.0, 0)}.items()}
G = dict(nodes=N, edges=E, pos=P)
A = [1, 2, 3]
steps = []; seen = ["·"]; ans = []; path = ["·"]
steps.append(gcard(G, hl="·", dim=[x for x in N if x != "·"], arrays=[lst(["∅"], "ds"), lst(["F", "F", "F"], "freq")], check="f([], freq all false)", en="Root: nothing picked yet.", hi="Root: abhi kuch nahi liya.", title="start"))
def go(cur, freq):
    nid = "".join(map(str, cur)) or "·"
    if len(cur) == 3:
        ans.append("[" + ",".join(map(str, cur)) + "]")
        steps.append(gcard(G, hl=nid, ok=[x for x in seen if x != nid], dim=[x for x in N if x not in seen], pe=list(zip(path, path[1:])), arrays=[lst(cur, "ds"), lst(["T" if f else "F" for f in freq], "freq"), lst(ans, "ans", ok=[len(ans) - 1])], check=f"ds.size() == 3 → save {ans[-1]}", en="Leaf = one permutation.", hi="Leaf = ek permutation.", title=f"save {ans[-1]}"))
        return
    for i in range(3):
        if freq[i]:
            continue
        freq[i] = True; nxt = cur + [A[i]]; c = "".join(map(str, nxt))
        seen.append(c); path.append(c)
        skipped = [A[j] for j in range(3) if freq[j] and j != i]
        steps.append(gcard(G, hl=c, ok=[x for x in seen if x != c], dim=[x for x in N if x not in seen], pe=list(zip(path, path[1:])), arrays=[lst(nxt, "ds"), lst(["T" if f else "F" for f in freq], "freq", hl=[i])], vars={"i": i}, check=f"in f({nid}): i = {i}, freq[{i}] false → mark, ds.add({A[i]})" + (f" (skip used {skipped})" if skipped else ""), en="Case 2: pick an unused element.", hi="Case 2: unused element lo.", title=f"pick {A[i]}"))
        go(nxt, freq)
        path.pop(); freq[i] = False
        if len(cur) < 2:
            steps.append(gcard(G, hl=nid, ok=[x for x in seen if x != nid], dim=[x for x in N if x not in seen], pe=list(zip(path, path[1:])), arrays=[lst(cur or ["∅"], "ds"), lst(["T" if f else "F" for f in freq], "freq", ok=[i])], vars={"i": i}, check=f"back in f({nid}): ds.remove({A[i]}), freq[{i}] = false", en="Case 3: backtrack, next i.", hi="Case 3: backtrack, agla i.", title=f"undo {A[i]}"))
go([], [False] * 3)
steps.append(gcard(G, ok=N, arrays=[lst(ans, "ans")], vars={"count": len(ans)}, final=True, en="3! = 6 permutations.", hi="3! = 6 permutations."))
for _s in steps: _s["wide"] = True
DRY = {"optimal": {"input": "nums = [1, 2, 3]", "steps": steps}}
