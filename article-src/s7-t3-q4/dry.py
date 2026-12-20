from dryhelp import mstep
M = [[1, 1], [1, 1]]
o = [mstep(M, hl=[(0, 0)], vars={"path": '""'}, check="start (0,0), mark", en="Try D first.", hi="Pehle D.", title="start"),
     mstep(M, ok=[(0, 0)], hl=[(1, 0)], vars={"path": '"D"'}, check="D → (1,0); L out; R → (1,1)", en="Down, then right.", hi="Neeche, phir right.", title="D"),
     mstep(M, ok=[(0, 0), (1, 0), (1, 1)], vars={"path": '"DR"', "ans": "[DR]"}, check="(1,1) reached → save DR", en="First path.", hi="Pehla path.", title="DR"),
     mstep(M, ok=[(0, 0)], hl=[(0, 1)], vars={"path": '"R"'}, check="back at (0,0): L out, R → (0,1)", en="Unmarked (1,0) on the way back.", hi="Wapas aate (1,0) unmark.", title="R"),
     mstep(M, ok=[(0, 0), (0, 1), (1, 1)], vars={"path": '"RD"', "ans": "[DR, RD]"}, check="D → (1,1) → save RD", en="Second path.", hi="Doosra path.", title="RD"),
     mstep(M, final=True, vars={"answer": "[DR, RD]"}, en="Sorted because D < R.", hi="Sorted kyunki D < R.")]
DRY = {"brute": {"input": "[[1,1],[1,1]]", "steps": o}, "optimal": {"input": "[[1,1],[1,1]]", "steps": o}}
