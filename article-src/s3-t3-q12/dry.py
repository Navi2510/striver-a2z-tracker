from dryhelp import step
A = [2, 3, -2, 4]; n = 4
b = []; best = None
for i in range(n):
    p = 1
    for j in range(i, n):
        p *= A[j]; best = p if best is None else max(best, p)
        b.append(step(A, ptr={"i": i, "j": j}, hl=list(range(i, j+1)), vars={"prod": p, "best": best}, check=f"prod = {p}", en="Product of this window.", hi="Is window ka product.", title=f"i={i}, j={j}"))
b.append(step(A, ok=[0, 1], vars={"answer": best}, final=True, en="Return 6.", hi="6 return."))
o1 = []; pre = suf = 1; ans = None
for i in range(n):
    if pre == 0: pre = 1
    if suf == 0: suf = 1
    pre *= A[i]; suf *= A[n-1-i]; ans = max(x for x in [ans, pre, suf] if x is not None)
    o1.append(step(A, ptr={"i": i, "n-1-i": n-1-i} if i != n-1-i else {"i": i}, hl=[i, n-1-i], vars={"pre": pre, "suff": suf, "ans": ans}, check=f"pre *= {A[i]}, suff *= {A[n-1-i]}", en="Scan both ends.", hi="Dono kinare scan.", title=f"i = {i}"))
o1.append(step(A, ok=[0, 1], vars={"answer": ans}, final=True, en="Return 6.", hi="6 return."))
B2 = [-2, 3, -4]; mx = mn = an = B2[0]; o2 = [step(B2, ptr={"i": 0}, hl=[0], vars={"maxEnd": mx, "minEnd": mn, "ans": an}, en="Start with the first element.", hi="Pehle element se shuru.", title="i = 0")]
for i in range(1, 3):
    x = B2[i]; sw = x < 0
    if sw: mx, mn = mn, mx
    mx = max(x, mx * x); mn = min(x, mn * x); an = max(an, mx)
    o2.append(step(B2, ptr={"i": i}, hl=[i], vars={"maxEnd": mx, "minEnd": mn, "ans": an}, changed=["maxEnd", "minEnd"], check=("x < 0 → swap; " if sw else "") + f"maxEnd = {mx}, minEnd = {mn}", en=("Negative: swap then update." if sw else "Update."), hi=("Negative: swap phir update." if sw else "Update."), title=f"i = {i}"))
o2.append(step(B2, ok=[0, 1, 2], vars={"answer": an}, final=True, en="Return 24.", hi="24 return."))
DRY = {"brute": {"input": "nums = [2, 3, -2, 4]", "steps": b}, "optimal1": {"input": "nums = [2, 3, -2, 4]", "steps": o1}, "optimal2": {"input": "nums = [-2, 3, -4]", "steps": o2}}
