import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, 6]; root = build(V)
from collections import deque
q = deque([root]); res = []; steps = []; done = []
steps.append(card(V, hl=1, arrays=[lst([1], "queue")], check="push root", en="Start with the root.", hi="Root se shuru.", title="init"))
while q:
    size = len(q); level = []
    for _ in range(size):
        n = q.popleft(); level.append(n.val); done.append(n.val)
        for c in (n.left, n.right):
            if c: q.append(c)
        steps.append(card(V, hl=n.val, ok=done, arrays=[lst([x.val for x in q], "queue"), lst(level, "level"), lst([str(l) for l in res], "res")], vars={"size": size},
                          check=f"pop {n.val}" + (", push " + ", ".join(str(c.val) for c in (n.left, n.right) if c) if (n.left or n.right) else ""), en="Children go to the back.", hi="Children peeche.", title=f"pop {n.val}"))
    res.append(level)
    steps.append(card(V, ok=done, arrays=[lst([x.val for x in q], "queue"), lst([str(l) for l in res], "res", hl=[len(res) - 1])], check=f"level done → {level}", en="One level finished.", hi="Ek level khatam.", title=f"level {len(res) - 1}"))
steps.append(card(V, ok=done, vars={"answer": str(res)}, final=True, en="3 levels.", hi="3 levels."))
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": steps}}
