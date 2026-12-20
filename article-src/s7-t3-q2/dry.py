from dryhelp import mstep
G0 = [["A", "B"], ["C", "D"]]
o = [mstep(G0, hl=[(0, 0)], vars={"i": 0}, check="b[0][0] = A == word[0]", en="Start at A.", hi="A se start.", title="A"),
     mstep([["#", "B"], ["C", "D"]], ok=[(0, 0)], hl=[(0, 1)], vars={"i": 1}, check="mark A; neighbour (0,1) = B == word[1]", en="Matched B.", hi="B match.", title="B"),
     mstep([["#", "#"], ["C", "D"]], ok=[(0, 0), (0, 1)], hl=[(1, 1)], vars={"i": 2}, check="mark B; (0,0) is '#' → skip; (1,1) = D == word[2]", en="Matched D.", hi="D match.", title="D"),
     mstep([["#", "#"], ["C", "#"]], ok=[(0, 0), (0, 1), (1, 1)], vars={"i": 3}, check="i == 3 == len → true", en="All letters matched.", hi="Saare letters match.", title="done"),
     mstep(G0, ok=[(0, 0), (0, 1), (1, 1)], final=True, check="unmark on the way back", en="true (board restored).", hi="true (board restore).")]
DRY = {"optimal": {"input": 'board = [[A,B],[C,D]], word = "ABD"', "steps": o}}
