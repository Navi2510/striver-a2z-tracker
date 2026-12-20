from dryhelp import step, arr
A = [4, 8, 5, 2, 25]
o = []; st = []; ans = ["?"] * 5
for i in range(4, -1, -1):
    x = A[i]; p = []
    while st and st[-1] >= x: p.append(st.pop())
    ans[i] = st[-1] if st else -1
    o.append(step(arrays=[arr(A, "arr", ptr={"i": i}), arr(st + [x], "stack"), arr(ans, "ans", ok=[i])], check=(f"pop {p}; " if p else "") + f"ans = {ans[i]}", en="Scan.", hi="Scan.", title=f"x = {x}"))
    st.append(x)
o.append(step(arrays=[arr(ans, "ans")], final=True, en="[2, 5, 2, -1, -1]", hi="[2, 5, 2, -1, -1]"))
DRY = {"brute": {"input": "[4, 8, 5, 2, 25]", "steps": o}, "optimal": {"input": "[4, 8, 5, 2, 25]", "steps": o}}
