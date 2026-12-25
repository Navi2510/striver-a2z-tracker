from dryhelp import rec
M = {"2": "abc", "3": "def"}
o = []; out = []
def go(i, cur, st):
    if i == 2:
        out.append(cur); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], check=f'"{cur}" complete', en="Record.", hi="Record.", title=cur)); return
    for ch in M["23"[i]]:
        go(i + 1, cur + ch, st + [f"{'23'[i]}→{ch}"])
go(0, "", [])
o.append(rec([], out=out, outname="ans", final=True, en="3 × 3 = 9 strings.", hi="3 × 3 = 9 strings."))
DRY = {"optimal": {"input": 'digits = "23"', "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

MAP = {"2": "abc", "3": "def"}; D = "23"; ans = []
t = RT("node = letters so far; each level = one digit")
def go(i, cur, edge):
    t.call(cur or "·", edge=edge)
    if i == len(D):
        ans.append(cur)
        t.snap(f"i = {i} == len → save {cur}", en="Leaf.", hi="Leaf.", title=f"save {cur}", arrays=[lst(ans, "ans", ok=[len(ans) - 1])], vars={"i": i, "cur": cur})
        t.ret(); return
    t.snap(f"i = {i}: digit {D[i]} → letters {MAP[D[i]]}, try each", en="Branch on every letter.", hi="Har letter pe branch.", title=f"digit {D[i]}", arrays=[lst(list(MAP[D[i]]), "letters"), lst(ans, "ans")], vars={"i": i, "cur": cur or "∅"})
    for ch in MAP[D[i]]:
        go(i + 1, cur + ch, ch)
    t.ret()
go(0, "", None)
t.snap("3 × 3 = 9 combinations", en="Done.", hi="Done.", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": 'digits = "23"', "steps": t.steps()}
