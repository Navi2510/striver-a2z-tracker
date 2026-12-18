from dryhelp import step
A = [15, -2, 2, -8, 1, 7, 10, 23]
b = [step(A, ptr={"i": 1, "j": 5}, hl=[1, 2, 3, 4, 5], vars={"sum": 0, "maxi": 5}, check="sum(a[1..5]) = -2+2-8+1+7 = 0", en="The longest zero-sum window.", hi="Sabse lamba zero-sum window.", title="i=1, j=5"),
     step(A, ok=[1, 2, 3, 4, 5], vars={"answer": 5}, final=True, en="Return 5 (all other pairs checked too).", hi="5 return (baaki pairs bhi check).")]
o = []; f = {}; s = 0; mx = 0
for i, x in enumerate(A):
    s += x
    if s == 0: mx = i + 1; chk = "sum == 0 → whole prefix"
    elif s in f: L = i - f[s]; mx = max(mx, L); chk = f"{s} seen at {f[s]} → len {L}"
    else: f[s] = i; chk = f"store {s} → {i}"
    o.append(step(A, ptr={"i": i}, hl=[i], vars={"sum": s, "maxi": mx, "first": "{" + ", ".join(f"{k}:{v}" for k, v in f.items()) + "}"}, check=chk, en=chk, hi=chk, title=f"i = {i}"))
o.append(step(A, ok=[1, 2, 3, 4, 5], vars={"answer": mx}, final=True, en="Return 5.", hi="5 return."))
I = "arr = [15, -2, 2, -8, 1, 7, 10, 23]"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
