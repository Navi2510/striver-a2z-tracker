from dryhelp import step
A = [1, 1, 2, 2, 3, 4, 4, 5, 5]; n = len(A)
b = []
for i in range(n):
    l = i == 0 or A[i] != A[i-1]; r = i == n - 1 or A[i] != A[i+1]
    b.append(step(A, name="nums", ptr={"i": i}, ok=[i] if l and r else None, hl=None if l and r else [i], check=f"nums[{i}] = {A[i]}: " + ("differs from both ✅" if l and r else "has an equal neighbour"), en="Neighbour check.", hi="Padosi check.", title=f"i = {i}"))
    if l and r: break
b.append(step(A, name="nums", ok=[4], vars={"answer": 3}, final=True, en="Single = 3.", hi="Single = 3."))
o = [step(A, name="nums", hl=[0, 1, 7, 8], check="nums[0] == nums[1], nums[8] == nums[7]", en="Edges are paired; search [1..7].", hi="Edges paired; [1..7] me search.", title="edges")]
lo, hi = 1, n - 2
A2 = [1, 1, 2, 2, 4, 4, 3, 5, 5]
while lo <= hi:
    m = lo + (hi - lo) // 2; dim = [i for i in range(n) if i < lo or i > hi]; P = {"L": lo, "M": m, "H": hi}
    if A[m] != A[m-1] and A[m] != A[m+1]:
        o.append(step(A, name="nums", ptr=P, ok=[m], dim=dim, check=f"{A[m]} ≠ {A[m-1]} and {A[m]} ≠ {A[m+1]} ✅", en="Found the single element.", hi="Single element mil gaya.", title=f"mid = {m}")); break
    left = (m % 2 == 1 and A[m] == A[m-1]) or (m % 2 == 0 and A[m] == A[m+1])
    o.append(step(A, name="nums", ptr=P, hl=[m], dim=dim, check=f"mid {m} ({'odd' if m % 2 else 'even'}): " + ("(even, odd) pair → left side → go right" if left else "(odd, even) pair → right side → go left"), en="Parity test.", hi="Parity test.", title=f"mid = {m}"))
    if left: lo = m + 1
    else: hi = m - 1
o.append(step(A, name="nums", ok=[4], vars={"answer": 3}, final=True, en="Answer 3.", hi="Answer 3."))
B2 = [1, 1, 2, 3, 3, 4, 4, 8, 8]
o2 = []; lo, hi = 1, len(B2) - 2
while lo <= hi:
    m = lo + (hi - lo) // 2; dim = [i for i in range(len(B2)) if i < lo or i > hi]; P = {"L": lo, "M": m, "H": hi}
    if B2[m] != B2[m-1] and B2[m] != B2[m+1]:
        o2.append(step(B2, name="nums", ptr=P, ok=[m], dim=dim, check=f"{B2[m]} ≠ {B2[m-1]} and {B2[m]} ≠ {B2[m+1]} ✅", en="Found.", hi="Mil gaya.", title=f"mid = {m}")); break
    left = (m % 2 == 1 and B2[m] == B2[m-1]) or (m % 2 == 0 and B2[m] == B2[m+1])
    o2.append(step(B2, name="nums", ptr=P, hl=[m], dim=dim, vars=({"low": f"{lo} → {m+1}"} if left else {"high": f"{hi} → {m-1}"}), changed=["low" if left else "high"], check=f"mid {m} ({'odd' if m % 2 else 'even'}), nums[mid] = {B2[m]}: " + ("(even, odd) pair → go right" if left else "(odd, even) pair → go left"), en="Parity test.", hi="Parity test.", title=f"[2nd example] mid = {m}"))
    if left: lo = m + 1
    else: hi = m - 1
o = o[:-1] + [step(A, name="nums", ok=[4], vars={"answer": 3}, en="Example 1 done in one probe. Now a case that needs moves:", hi="Example 1 ek probe me. Ab ek case jahan move lagte hain:", title="answer 3")] + o2 + [step(B2, name="nums", ok=[2], vars={"answer": 2}, final=True, en="Single = 2.", hi="Single = 2.")]
I = "nums = [1, 1, 2, 2, 3, 4, 4, 5, 5]"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I + "  (then [1, 1, 2, 3, 3, 4, 4, 8, 8])", "steps": o}}
