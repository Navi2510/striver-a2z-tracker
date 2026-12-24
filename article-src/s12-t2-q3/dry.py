from dryhelp import step, arr
A = [2, 3, 1, 1, 4]; j = l = r = 0; o = []
while r < len(A) - 1:
    far = max(i + A[i] for i in range(l, r + 1))
    o.append(step(arrays=[arr(A, "nums", hl=list(range(l, r + 1)), ptr={"l": l, "r": r})], vars={"jumps": j, "farthest": far}, check=f"window [{l}, {r}] reaches up to {far}", en="Next window = [r + 1, farthest].", hi="Agli window = [r + 1, farthest].", title=f"window {j}"))
    l, r, j = r + 1, far, j + 1
o.append(step(arrays=[arr(A, "nums", hl=list(range(l, min(r, 4) + 1)))], vars={"jumps": j}, check=f"r = {r} ≥ 4 → done", en="Last index covered.", hi="Last index cover.", title=f"window {j}"))
o.append(step(vars={"answer": j}, final=True, en="2 jumps.", hi="2 jumps."))
b = [step(arrays=[arr([0, "∞", "∞", "∞", "∞"], "dp")], en="Start.", hi="Start.", title="init"),
     step(arrays=[arr([0, 1, 1, "∞", "∞"], "dp", hl=[1, 2])], check="i = 0 (jump 2) → dp[1], dp[2] = 1", en="Relax.", hi="Relax.", title="i = 0"),
     step(arrays=[arr([0, 1, 1, 2, 2], "dp", hl=[2, 3, 4])], check="i = 1 (jump 3) → dp[2..4] = min(·, 2)", en="Relax.", hi="Relax.", title="i = 1"),
     step(arrays=[arr([0, 1, 1, 2, 2], "dp", ok=[4])], check="i = 2, 3 change nothing", en="Done.", hi="Done.", title="rest"),
     step(vars={"answer": 2}, final=True, en="dp[4] = 2.", hi="dp[4] = 2.")]
DRY = {"brute": {"input": "nums = [2, 3, 1, 1, 4]", "steps": b}, "optimal": {"input": "nums = [2, 3, 1, 1, 4]", "steps": o}}
