from dryhelp import rec
o = [rec(['"2"'], vars={"value": 2, "last": 2}, check="first number 2", en="No operator before it.", hi="Iske pehle operator nahi.", title="2"),
     rec(['"2"', '"2+3"'], vars={"value": 5, "last": 3}, check="+3: value 5, last 3", en="Plus.", hi="Plus.", title="2+3"),
     rec(['"2"', '"2+3"', '"2+3*4"'], vars={"value": 14, "last": 12}, check="*4: 5 − 3 + 3·4 = 14", en="Multiply only the last term.", hi="Sirf last term multiply.", title="2+3*4"),
     rec(['"2"', '"2*3"'], vars={"value": 6, "last": 6}, check="*3: 2 − 2 + 2·3 = 6", en="Back up; try * after 2.", hi="Wapas; 2 ke baad * try.", title="2*3"),
     rec(['"2"', '"2*3"', '"2*3+4"'], vars={"value": 10, "last": 4}, check="+4: 10 = target? (target 10) → save", out=["2*3+4"], outname="ans", outok=[0], en="Found with target 10.", hi="target 10 pe mila.", title="2*3+4"),
     rec([], out=["2*3+4"], outname="ans", final=True, check="all 9 operator choices + joined numbers (23, 34, 234) explored", en="Only 2*3+4 = 10.", hi="Sirf 2*3+4 = 10.")]
DRY = {"optimal": {"input": 'num = "234", target = 10', "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

num = "234"; target = 10; ans = []
t = RT("node = expression so far; edge = operator + next number", spread=0.75)
def go(i, expr, val, last, edge):
    t.call((expr if len(expr) <= 4 else expr[-4:]) or "·", edge=edge, lab=f"={val}")
    if i == len(num):
        ok = val == target
        if ok: ans.append(expr)
        t.snap(f"{expr} = {val}: " + ("== target → save" if ok else f"≠ {target}"), en="Leaf.", hi="Leaf.", title=expr, arrays=[lst(ans, "ans")], vars={"value": val, "last": last})
        t.ret("✓" if ok else "✗"); return
    for j in range(i, len(num)):
        part = num[i:j + 1]; cur = int(part)
        if i == 0:
            go(j + 1, part, cur, cur, part)
        else:
            go(j + 1, expr + "+" + part, val + cur, cur, "+" + part)
            go(j + 1, expr + "-" + part, val - cur, -cur, "-" + part)
            go(j + 1, expr + "*" + part, val - last + last * cur, last * cur, "*" + part)
    t.ret()
t.snap("try every split and every operator; '*' uses value − last + last·cur", en="Start.", hi="Shuru.", title="start", cur=None)
go(0, "", 0, 0, None)
t.snap("only 2*3+4 = 10", en="Done.", hi="Done.", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": 'num = "234", target = 10', "steps": t.steps()}
