from dryhelp import step, arr
A = [1, 3, -1, -3, 5, 3, 6, 7]; K = 3
o = []; dq = []; ans = []
for i, x in enumerate(A):
    m = []
    if dq and dq[0] <= i - K: m.append(f"front {A[dq.pop(0)]} out")
    while dq and A[dq[-1]] <= x: m.append(f"pop {A[dq.pop()]}")
    dq.append(i)
    if i >= K - 1: ans.append(A[dq[0]])
    o.append(step(arrays=[arr(A, "nums", ok=list(range(max(0, i - K + 1), i + 1)), ptr={"i": i}), arr([A[j] for j in dq], "deque (values)"), arr(ans or ["∅"], "ans")], check=("; ".join(m) + "; " if m else "") + f"push {x}", en="Window max at the front.", hi="Window max front pe.", title=f"i = {i}"))
o.append(step(arrays=[arr(ans, "ans")], final=True, en="[3,3,5,5,6,7]", hi="[3,3,5,5,6,7]"))
bb = [step(arrays=[arr(A, "nums", ok=list(range(i, i + K)))], vars={"max": max(A[i:i + K])}, check=f"scan window {i}..{i + K - 1}", en="k comparisons.", hi="k comparisons.", title=f"window {i}") for i in range(len(A) - K + 1)]
bb.append(step(vars={"answer": "[3,3,5,5,6,7]"}, final=True, en="O(n·k).", hi="O(n·k)."))
DRY = {"brute": {"input": "[1,3,-1,-3,5,3,6,7], k = 3", "steps": bb}, "optimal": {"input": "[1,3,-1,-3,5,3,6,7], k = 3", "steps": o}}
