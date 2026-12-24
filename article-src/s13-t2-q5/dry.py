import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

from dryhelp import tree as TT
P = [1, 2, 3, None, 4]; Qv = [1, 2, 3, None, 5]; p = build(P); q = build(Qv); steps = []; okp = []
def S(a, b):
    if not a and not b: return True
    if not a or not b:
        steps.append(tstep([TT(P, name="p", ok=okp), TT(Qv, name="q", ok=okp)], check="one is null → false", en="Shapes differ.", hi="Shape alag.", title="null mismatch")); return False
    same = a.val == b.val
    steps.append(tstep([TT(P, name="p", hl=[a.val], ok=[x for x in okp]), TT(Qv, name="q", hl=[b.val], ok=[x for x in okp if x in Qv])], check=f"p {a.val} vs q {b.val} → " + ("equal, go down" if same else "different → false"), en="Compare the pair.", hi="Pair compare.", title=f"{a.val} vs {b.val}"))
    if not same: return False
    okp.append(a.val)
    return S(a.left, b.left) and S(a.right, b.right)
r = S(p, q)
steps.append(tstep([TT(P, name="p", ok=okp), TT(Qv, name="q", ok=okp)], vars={"answer": str(r).lower()}, final=True, en="First difference ends it.", hi="Pehla farak = khatam."))
b = [tstep([TT(P, name="p"), TT(Qv, name="q")], vars={"ser(p)": "1,2,#,4,#,#,3,#,#,", "ser(q)": "1,2,#,5,#,#,3,#,#,"}, check="strings differ at 4 vs 5", en="Compare strings.", hi="Strings compare.", title="serialize"),
     tstep([TT(P, name="p"), TT(Qv, name="q")], vars={"answer": "false"}, final=True, en="Different.", hi="Alag.")]
DRY = {"brute": {"input": "p = [1, 2, 3, null, 4], q = [1, 2, 3, null, 5]", "steps": b}, "optimal": {"input": "p = [1, 2, 3, null, 4], q = [1, 2, 3, null, 5]", "steps": steps}}
