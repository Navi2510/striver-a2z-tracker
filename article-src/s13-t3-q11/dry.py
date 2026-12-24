import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to, ser

V = [1, 2, 3, None, None, 4, 5]; root = build(V)
from collections import deque
q = deque([root]); toks = []; steps = []; done = []
while q:
    n = q.popleft()
    if n is None:
        toks.append("#"); continue
    toks.append(str(n.val)); done.append(n.val); q.append(n.left); q.append(n.right)
    steps.append(card(V, hl=n.val, ok=done, arrays=[lst(toks, "string"), lst([x.val if x else "#" for x in q], "queue")], check=f"write {n.val}, push its two children (null too)", en="Serialize level by level.", hi="Level by level serialize.", title=f"write {n.val}"))
steps.append(card(V, ok=done, arrays=[lst(toks, "string", ok=list(range(len(toks))))], check="remaining nulls written as #", en="Serialized.", hi="Serialized.", title="string done"))
class N2:
    def __init__(s, v): s.val = v; s.left = None; s.right = None
r = N2(int(toks[0])); qq = deque([r]); i = 1
steps.append(card(ser(r), hl=r.val, arrays=[arr(toks, "tokens", hl=[0])], check="token 0 → root", en="Rebuild starts.", hi="Rebuild shuru.", title="read root"))
while qq and i < len(toks):
    n = qq.popleft(); got = []
    for side in ("left", "right"):
        if i < len(toks) and toks[i] != "#":
            c = N2(int(toks[i])); setattr(n, side, c); qq.append(c); got.append(f"{side} {toks[i]}")
        i += 1
    if got:
        steps.append(card(ser(r), hl=n.val, arrays=[arr(toks, "tokens", ok=list(range(i)))], check=f"{n.val}: " + ", ".join(got), en="Next two tokens = children.", hi="Agle do tokens = children.", title=f"attach to {n.val}"))
steps.append(card(ser(r), ok=[1, 2, 3, 4, 5], vars={"answer": str(ser(r)).replace("None", "null")}, final=True, en="Same tree back.", hi="Wahi tree wapas."))
b = [card(V, arrays=[lst("1,2,#,#,3,4,#,#,5,#,#".split(","), "preorder string")], check="preorder with # for null", en="Serialize.", hi="Serialize.", title="write"),
     card(V, ok=[1, 2, 3, 4, 5], check="read 1 → left: 2 (#, # → leaf) → right: 3 → 4 (leaf), 5 (leaf)", en="Deserialize in the same order.", hi="Same order me deserialize.", title="read"),
     card(V, vars={"answer": "[1, 2, 3, null, null, 4, 5]"}, final=True, en="Same tree.", hi="Wahi tree.")]
DRY = {"brute": {"input": "root = [1, 2, 3, null, null, 4, 5]", "steps": b}, "optimal": {"input": "root = [1, 2, 3, null, null, 4, 5]", "steps": steps}}
