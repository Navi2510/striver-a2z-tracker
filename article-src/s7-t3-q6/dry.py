from dryhelp import step, arr
o = [step(arrays=[arr([1, 0, 0], "color[0..2]", ok=[0])], check="node 0: colour 1", en="Triangle 0-1-2, m = 2.", hi="Triangle 0-1-2, m = 2.", title="node 0"),
     step(arrays=[arr([1, 2, 0], "color[0..2]", ok=[1])], check="node 1: colour 1 clashes with 0 → colour 2", en="Second colour.", hi="Doosra colour.", title="node 1"),
     step(arrays=[arr([1, 2, 0], "color[0..2]", hl=[2])], check="node 2: c1 clashes with 0, c2 clashes with 1 → false", en="No colour fits.", hi="Koi colour fit nahi.", title="node 2 ✂"),
     step(arrays=[arr([1, 0, 0], "color[0..2]", hl=[1])], check="back to node 1: no more colours → false", en="Backtrack.", hi="Backtrack.", title="backtrack"),
     step(arrays=[arr([2, 1, 0], "color[0..2]", hl=[2])], check="node 0 = 2 → node 1 = 1 → node 2 stuck again", en="Symmetric, also fails.", hi="Symmetric, ye bhi fail.", title="retry"),
     step(vars={"answer": "false"}, final=True, en="A triangle can't be 2-coloured (with m = 3 node 2 gets colour 3 → true).", hi="Triangle 2 colours me nahi (m = 3 pe node 2 ko colour 3 → true).")]
DRY = {"optimal": {"input": "v = 3, edges = [[0,1],[1,2],[0,2]], m = 2", "steps": o}}
