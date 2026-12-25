from dryhelp import step, arr
o = [step(arrays=[arr([1, 0, 0], "color[0..2]", ok=[0])], check="node 0: colour 1", en="Triangle 0-1-2, m = 2.", hi="Triangle 0-1-2, m = 2.", title="node 0"),
     step(arrays=[arr([1, 2, 0], "color[0..2]", ok=[1])], check="node 1: colour 1 clashes with 0 → colour 2", en="Second colour.", hi="Doosra colour.", title="node 1"),
     step(arrays=[arr([1, 2, 0], "color[0..2]", hl=[2])], check="node 2: c1 clashes with 0, c2 clashes with 1 → false", en="No colour fits.", hi="Koi colour fit nahi.", title="node 2 ✂"),
     step(arrays=[arr([1, 0, 0], "color[0..2]", hl=[1])], check="back to node 1: no more colours → false", en="Backtrack.", hi="Backtrack.", title="backtrack"),
     step(arrays=[arr([2, 1, 0], "color[0..2]", hl=[2])], check="node 0 = 2 → node 1 = 1 → node 2 stuck again", en="Symmetric, also fails.", hi="Symmetric, ye bhi fail.", title="retry"),
     step(vars={"answer": "false"}, final=True, en="A triangle can't be 2-coloured (with m = 3 node 2 gets colour 3 → true).", hi="Triangle 2 colours me nahi (m = 3 pe node 2 ko colour 3 → true).")]
DRY = {"optimal": {"input": "v = 3, edges = [[0,1],[1,2],[0,2]], m = 2", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

V = 3; adj = {0: [1, 2], 1: [0, 2], 2: [0, 1]}; m = 2; color = [0] * V
t = RT("node = (node, colour); ✗ = neighbour has that colour")
def solve(node, edge):
    t.call(f"n{node}" if node < V else "✓", edge=edge)
    if node == V:
        t.snap("all nodes coloured → true", en="Success.", hi="Success.", title="true", arrays=[lst(color, "color")], vars={"node": node})
        t.ret("T"); return True
    for c in range(1, m + 1):
        bad = [nb for nb in adj[node] if color[nb] == c]
        t.call(f"c{c}", edge=f"c{c}")
        if bad:
            t.snap(f"node {node}, colour {c}: neighbour {bad[0]} already has colour {c} → skip", en="Conflict.", hi="Conflict.", title=f"✗ n{node}=c{c}", arrays=[lst(color, "color", hl=[node])], vars={"node": node, "c": c})
            t.ret("✗"); continue
        color[node] = c
        t.snap(f"node {node}, colour {c}: no conflict → assign, go to node {node + 1}", en="Assign and recurse.", hi="Assign aur recursion.", title=f"n{node}=c{c}", arrays=[lst(color, "color", hl=[node])], vars={"node": node, "c": c})
        if solve(node + 1, None):
            t.ret("T"); t.ret("T"); return True
        color[node] = 0
        t.snap(f"back at node {node}: colour {c} failed below → reset to 0", en="Backtrack.", hi="Backtrack.", title=f"undo n{node}", arrays=[lst(color, "color", hl=[node])], vars={"node": node, "c": c})
        t.ret("F")
    t.snap(f"node {node}: no colour works → false", en="Fail upward.", hi="Upar fail.", title="false", arrays=[lst(color, "color")], vars={"node": node})
    t.ret("F"); return False
r = solve(0, None)
t.snap("a triangle needs 3 colours", en="false with m = 2.", hi="m = 2 pe false.", final=True, vars={"answer": str(r).lower()}, cur=None)
DRY["optimal"] = {"input": "v = 3, edges = [[0,1],[1,2],[0,2]], m = 2", "steps": t.steps()}
