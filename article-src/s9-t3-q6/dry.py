from dryhelp import step, arr
A = [3, 1, 2, 4]
b = [step(vars={"i": 0, "sum": 3 + 1 + 1 + 1}, check="[3]3 [3,1]1 [3,1,2]1 [3,1,2,4]1", en="Start 0.", hi="Start 0.", title="i = 0"),
     step(vars={"i": 1, "sum": 6 + 3}, check="[1]1 [1,2]1 [1,2,4]1", en="Start 1.", hi="Start 1.", title="i = 1"),
     step(vars={"i": 2, "sum": 9 + 4}, check="[2]2 [2,4]2", en="Start 2.", hi="Start 2.", title="i = 2"),
     step(vars={"answer": 17}, final=True, check="[4]4", en="17.", hi="17.")]
o = [step(arrays=[arr(A, "arr"), arr([-1, -1, 1, 2], "pse"), arr([1, 4, 4, 4], "nse")], check="monotonic stacks give PSE / NSE", en="Boundaries.", hi="Boundaries.", title="pse/nse"),
     step(arrays=[arr(A, "arr", ok=[0])], vars={"left": 1, "right": 1, "contrib": 3}, check="3: (0−(−1))·(1−0) = 1 → 3", en="3 is min of [3] only.", hi="3 sirf [3] ka min.", title="i = 0"),
     step(arrays=[arr(A, "arr", ok=[1])], vars={"left": 2, "right": 3, "contrib": 6}, check="1: 2·3 = 6 subarrays → 6", en="1 dominates.", hi="1 chha gaya.", title="i = 1"),
     step(arrays=[arr(A, "arr", ok=[2])], vars={"left": 1, "right": 2, "contrib": 4}, check="2: 1·2 → 4", en="[2], [2,4].", hi="[2], [2,4].", title="i = 2"),
     step(arrays=[arr(A, "arr", ok=[3])], vars={"left": 1, "right": 1, "contrib": 4}, check="4: 1·1 → 4", en="[4].", hi="[4].", title="i = 3"),
     step(vars={"answer": 17}, final=True, check="3 + 6 + 4 + 4 = 17", en="O(n).", hi="O(n).")]
DRY = {"brute": {"input": "[3, 1, 2, 4]", "steps": b}, "optimal": {"input": "[3, 1, 2, 4]", "steps": o}}
