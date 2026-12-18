from dryhelp import step, arr
n = 36; s = []; r = []
for i in range(1, n+1):
    ok = n % i == 0
    if ok: r.append(i)
    if ok or i in (5, 7, 8):
        s.append(step(arrays=[arr(r if r else ["∅"], "res", ok=[len(r)-1] if ok else None)], vars={"i": i}, check=f"36 % {i} = {36 % i} " + ("✅" if ok else "❌"), en=(f"{i} is a divisor." if ok else f"{i} is not."), hi=(f"{i} divisor hai." if ok else f"{i} nahi hai."), title=f"i = {i}"))
s.append(step(arrays=[arr(r, "res", ok=list(range(len(r))))], final=True, en="Checked all 36 numbers (non-divisors after 8 not shown).", hi="Saare 36 numbers check kiye (8 ke baad ke non-divisors nahi dikhaye)."))
o = []; r = []; i = 1
while i * i <= n:
    ok = n % i == 0
    if ok:
        r.append(i)
        if n // i != i: r.append(n // i)
    o.append(step(arrays=[arr(r if r else ["∅"], "res", ok=([len(r)-1, len(r)-2] if ok and n//i != i else [len(r)-1]) if ok else None)], vars={"i": i, "n/i": n // i}, check=f"{i}*{i}={i*i} <= 36 · 36 % {i} = {36 % i} " + ("✅" if ok else "❌"),
                   en=((f"Add {i} and partner {n//i}." if n // i != i else f"{i} × {i} = 36: add {i} only once.") if ok else f"{i} is not a divisor."), hi=((f"{i} aur partner {n//i} add." if n // i != i else f"{i} × {i} = 36: {i} sirf ek baar.") if ok else f"{i} divisor nahi."), title=f"i = {i}"))
    i += 1
r.sort()
o.append(step(arrays=[arr(r, "res", ok=list(range(len(r))))], check="7*7 = 49 > 36 → stop, then sort", final=True, en="Sort → final list.", hi="Sort → final list."))
DRY = {"brute": {"input": "n = 36", "steps": s}, "optimal": {"input": "n = 36", "steps": o}}
