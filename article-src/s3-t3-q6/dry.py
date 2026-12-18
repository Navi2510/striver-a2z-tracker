from dryhelp import step
A = [4, 2, 2, 6, 4]; k = 6
b = []; cnt = 0
for i in range(5):
    xr = 0
    for j in range(i, 5):
        xr ^= A[j]
        if xr == k:
            cnt += 1
            b.append(step(A, ptr={"i": i, "j": j}, hl=list(range(i, j + 1)), vars={"xr": xr, "cnt": cnt}, changed=["cnt"], check=f"xor(a[{i}..{j}]) = 6 ✅", en="Count it.", hi="Gino.", title=f"i={i}, j={j}"))
b.append(step(A, vars={"answer": cnt}, final=True, en="4 subarrays (only the hits are shown).", hi="4 subarrays (sirf hits dikhaye)."))
o = [step(A, vars={"freq": "{0:1}", "xr": 0, "cnt": 0}, en="Empty prefix has xor 0.", hi="Khali prefix ka xor 0.", title="init")]; f = {0: 1}; xr = 0; cnt = 0
for i, x in enumerate(A):
    xr ^= x; need = xr ^ k; add = f.get(need, 0); cnt += add; f[xr] = f.get(xr, 0) + 1
    o.append(step(A, ptr={"i": i}, hl=[i], vars={"xr": xr, "need": need, "cnt": cnt, "freq": "{" + ", ".join(f"{a}:{v}" for a, v in f.items()) + "}"}, changed=["cnt"] if add else ["freq"], check=f"need = {xr} ^ 6 = {need} → freq {add}", en=f"+{add} subarrays.", hi=f"+{add} subarrays.", title=f"i = {i}"))
o.append(step(A, vars={"answer": cnt}, final=True, en="Return 4.", hi="4 return."))
I = "a = [4, 2, 2, 6, 4], k = 6"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
