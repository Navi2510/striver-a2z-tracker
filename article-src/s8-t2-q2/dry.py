from dryhelp import step, arr
A = [1, 2, 3, 2, 3, 1, 3]
b = [step(arrays=[arr(A, "arr"), arr(["1:2", "2:2", "3:3"], "freq", ok=[2])], check="3 has an odd count", vars={"answer": 3}, final=True, en="Map lookup.", hi="Map lookup.")]
o = []; x = 0
for i, v in enumerate(A):
    x ^= v
    o.append(step(arrays=[arr(A, "arr", ptr={"i": i}, ok=list(range(i + 1)))], vars={"x": x}, changed=["x"], check=f"x ^= {v} → {x}", en="Keep XOR-ing.", hi="XOR karte raho.", title=f"i = {i}"))
o.append(step(vars={"answer": x}, final=True, en="Pairs cancelled, 3 left.", hi="Pairs cancel, 3 bacha."))
DRY = {"brute": {"input": "[1, 2, 3, 2, 3, 1, 3]", "steps": b}, "optimal": {"input": "[1, 2, 3, 2, 3, 1, 3]", "steps": o}}
