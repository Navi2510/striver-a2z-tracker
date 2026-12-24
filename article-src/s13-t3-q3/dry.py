import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [1, 3, 2, 5, None, None, 9, 6, None, 7]; root = build(V)
from collections import deque
def run(norm):
    q = deque([(root, 0)]); best = 0; lab = {}; steps = []; seen = []
    while q:
        mn = q[0][1]; first = last = 0; level = []
        for i in range(len(q)):
            n, raw = q.popleft(); idx = raw - mn if norm else raw; lab[n.val] = str(idx); level.append(n.val); seen.append(n.val)
            if i == 0: first = idx
            last = idx
            if n.left: q.append((n.left, 2 * idx + 1))
            if n.right: q.append((n.right, 2 * idx + 2))
        old = best; best = max(best, last - first + 1)
        steps.append(card(V, hl=level, ok=seen, lab=dict(lab), vars={"first": first, "last": last, "width": last - first + 1, "best": best}, changed=["best"] if best != old else None, check=f"level {level}: {last} − {first} + 1 = {last - first + 1}" + (f" (indices shifted by −{mn})" if norm and mn else ""), en="Label = index on this level.", hi="Label = is level pe index.", title=f"level {len(steps)}"))
    steps.append(card(V, ok=seen, lab=lab, vars={"answer": best}, final=True, en="Widest level = 7.", hi="Sabse chauda level = 7."))
    return steps
DRY = {"brute": {"input": "root = [1, 3, 2, 5, null, null, 9, 6, null, 7]", "steps": run(False)}, "optimal": {"input": "root = [1, 3, 2, 5, null, null, 9, 6, null, 7]", "steps": run(True)}}
