from dryhelp import step, arr
A = [3, 4, 2, 7, 5, 8, 10, 6]
o = [step(arrays=[arr(A, "arr", ptr={"idx": 0}, ok=[1, 3, 4, 5, 6, 7], dim=[2])], vars={"cnt": 6}, check="bigger than 3: 4, 7, 5, 8, 10, 6", en="Query 0.", hi="Query 0.", title="idx 0"),
     step(arrays=[arr(A, "arr", ptr={"idx": 5}, ok=[6], dim=[7])], vars={"cnt": 1}, check="bigger than 8: 10", en="Query 5.", hi="Query 5.", title="idx 5"),
     step(vars={"answer": "[6, 1]"}, final=True, en="One scan per query.", hi="Har query ek scan.")]
DRY = {"brute": {"input": "arr = [3, 4, 2, 7, 5, 8, 10, 6], indices = [0, 5]", "steps": o}}
