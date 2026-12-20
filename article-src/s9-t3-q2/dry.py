from dryhelp import step, arr
A = [1, 2, 1]; n = 3
o = []; st = []; ans = ["?"] * 3
for i in range(2 * n - 1, -1, -1):
    x = A[i % n]
    while st and st[-1] <= x: st.pop()
    if i < n: ans[i] = st[-1] if st else -1
    o.append(step(arrays=[arr(A + A, "virtual 2n", ptr={"i": i}, dim=list(range(3, 6)) if i < n else None), arr(st + [x], "stack"), arr(ans, "ans")], check=f"x = {x}" + (f" → ans[{i}] = {ans[i]}" if i < n else " (2nd copy: only builds the stack)"), en="Scan.", hi="Scan.", title=f"i = {i}"))
    st.append(x)
o.append(step(arrays=[arr(ans, "ans")], final=True, en="[2, -1, 2]", hi="[2, -1, 2]"))
DRY = {"brute": {"input": "[1, 2, 1]", "steps": o}, "optimal": {"input": "[1, 2, 1]", "steps": o}}
