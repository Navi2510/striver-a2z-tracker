import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 2, 3, 4, 4, 3]; root = build(V); steps = []; okv = []
def M(a, b, tag):
    if not a and not b: return True
    if not a or not b or a.val != b.val: return False
    steps.append(card(V, hl=[a.i, b.i], ok=list(okv), by="idx", arrays=[lst([a.val, b.val], f"{tag} pair", ok=[0, 1])], check=f"{tag}: {a.val} == {b.val} → check its outer and inner pairs", en="Equal → go deeper.", hi="Barabar → aur neeche.", title=f"{tag} {a.val}–{b.val}"))
    okv.extend([a.i, b.i])
    return M(a.left, b.right, "outer") and M(a.right, b.left, "inner")
r = M(root.left, root.right, "top")
steps.append(card(V, ok=okv, by="idx", vars={"answer": str(r).lower()}, final=True, en="All pairs mirrored.", hi="Saare pairs mirror."))
b = [card(V, hl=[0], by="idx", arrays=[lst([1], "level 0")], check="[1] palindrome ✓", en="Level 0.", hi="Level 0.", title="level 0"),
     card(V, hl=[1, 2], by="idx", arrays=[lst([2, 2], "level 1")], check="[2, 2] palindrome ✓", en="Level 1.", hi="Level 1.", title="level 1"),
     card(V, hl=[3, 4, 5, 6], by="idx", arrays=[lst([3, 4, 4, 3], "level 2")], check="[3, 4, 4, 3] palindrome ✓", en="Level 2.", hi="Level 2.", title="level 2"),
     card(V, vars={"answer": "true"}, final=True, en="Every level reads the same both ways.", hi="Har level dono taraf same.")]
DRY = {"brute": {"input": "root = [1, 2, 2, 3, 4, 4, 3]", "steps": b}, "optimal": {"input": "root = [1, 2, 2, 3, 4, 4, 3]", "steps": steps}}
