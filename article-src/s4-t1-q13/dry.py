from dryhelp import step
A = [1, 2, 1, 3, 5, 6, 4]; n = len(A)
b = []
for i in range(n):
    l = i == 0 or A[i-1] < A[i]; r = i == n - 1 or A[i] > A[i+1]
    b.append(step(A, name="nums", ptr={"i": i}, ok=[i] if l and r else None, hl=None if l and r else [i], check=f"leftOk {l}, rightOk {r}", en="Check both sides.", hi="Dono side check.", title=f"i = {i}"))
    if l and r: break
b.append(step(A, name="nums", ok=[1], vars={"answer": 1}, final=True, en="First peak found: index 1.", hi="Pehla peak: index 1."))
o = [step(A, name="nums", hl=[0, 6], check="nums[0] = 1 < 2, nums[6] = 4 < 6", en="Edges are not peaks; search [1..5].", hi="Edges peak nahi; [1..5] me search.", title="edges")]
lo, hi = 1, n - 2
while lo <= hi:
    m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]; P = {"L": lo, "M": m, "H": hi}
    if A[m] > A[m-1] and A[m] > A[m+1]:
        o.append(step(A, name="nums", ptr=P, ok=[m], dim=dim, check=f"{A[m]} > {A[m-1]} and {A[m]} > {A[m+1]} ✅", en="Peak!", hi="Peak!", title=f"mid = {m}")); ans = m; break
    up = A[m] > A[m-1]
    o.append(step(A, name="nums", ptr=P, hl=[m - 1, m, m + 1], dim=dim, vars=({"low": f"{lo} → {m+1}"} if up else {"high": f"{hi} → {m-1}"}), changed=["low" if up else "high"], check=f"{A[m-1]}, {A[m]}, {A[m+1]}: " + ("rising → peak on the right" if up else "falling → peak on the left"), en="Follow the uphill.", hi="Chadhai follow karo.", title=f"mid = {m}"))
    if up: lo = m + 1
    else: hi = m - 1
o.append(step(A, name="nums", ok=[ans], vars={"answer": ans}, final=True, en="Index 5 (value 6). Index 1 would also be accepted.", hi="Index 5 (value 6). Index 1 bhi accept hota."))
I = "nums = [1, 2, 1, 3, 5, 6, 4]"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
