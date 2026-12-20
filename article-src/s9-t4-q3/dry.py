from dryhelp import step, mstep
M = [[0, 1, 0], [0, 0, 0], [0, 1, 0]]
o = [mstep(M, hl=[(0, 2)], vars={"top": 0, "down": 2}, check="mat[0][2] = 0 → 0 doesn't know 2 → 2 out", en="down--.", hi="down--.", title="0 vs 2"),
     mstep(M, hl=[(0, 1)], vars={"top": 0, "down": 1}, check="mat[0][1] = 1 → 0 knows 1 → 0 out", en="top++.", hi="top++.", title="0 vs 1"),
     mstep(M, ok=[(0, 1), (2, 1)], vars={"candidate": 1}, check="row 1 all 0, column 1 all 1 → verified", en="Check the candidate.", hi="Candidate check.", title="verify"),
     mstep(M, final=True, vars={"answer": 1}, en="Celebrity = 1.", hi="Celebrity = 1.")]
DRY = {"brute": {"input": "[[0,1,0],[0,0,0],[0,1,0]]", "steps": o}, "optimal": {"input": "[[0,1,0],[0,0,0],[0,1,0]]", "steps": o}}
