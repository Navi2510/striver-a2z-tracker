from dryhelp import step
A = [10, 5, 10, 15, 10, 5]
s = [step(A, hl=[0, 2, 4], vars={"10": 3}, check="count(10) = 3", en="maxF = 3 (10), minF = 3 (10).", hi="maxF = 3 (10), minF = 3 (10).", title="10"),
     step(A, hl=[1, 5], dim=[0, 2, 4], vars={"5": 2}, check="count(5) = 2 < 3 → min = 5", en="New lowest: 5.", hi="Naya lowest: 5.", title="5"),
     step(A, hl=[3], dim=[0, 1, 2, 4, 5], vars={"15": 1}, check="count(15) = 1 < 2 → min = 15", en="New lowest: 15.", hi="Naya lowest: 15.", title="15"),
     step(vars={"highest": 10, "lowest": 15}, final=True, en="Return [10, 15].", hi="[10, 15] return.")]
o = [step(vars={"freq": "{10:3, 5:2, 15:1}"}, check="one pass of freq[x]++", en="Counts built.", hi="Counts ban gaye.", title="count"),
     step(vars={"maxE": 10, "maxF": 3, "minE": 10, "minF": 3}, changed=["maxE", "minE"], check="10 → 3", en="First entry sets both.", hi="Pehli entry dono set karti hai.", title="entry 10"),
     step(vars={"maxE": 10, "maxF": 3, "minE": 5, "minF": 2}, changed=["minE", "minF"], check="5 → 2 < 3", en="Lower count → min = 5.", hi="Kam count → min = 5.", title="entry 5"),
     step(vars={"maxE": 10, "maxF": 3, "minE": 15, "minF": 1}, changed=["minE", "minF"], check="15 → 1 < 2", en="Lower count → min = 15.", hi="Kam count → min = 15.", title="entry 15"),
     step(vars={"answer": "[10, 15]"}, final=True, en="Return [10, 15].", hi="[10, 15] return.")]
DRY = {"brute": {"input": "arr = [10, 5, 10, 15, 10, 5]", "steps": s}, "optimal": {"input": "arr = [10, 5, 10, 15, 10, 5]", "steps": o}}
