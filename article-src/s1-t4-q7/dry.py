from dryhelp import step
n = 29; s = []; c = 0
for i in range(1, n+1):
    ok = n % i == 0
    if ok: c += 1
    if ok or i in (2, 3, 5, 14, 28):
        s.append(step([29], name="n", vars={"i": i, "cnt": c}, changed=["cnt"] if ok else None, check=f"29 % {i} = {29 % i} " + ("✅" if ok else "❌"), en=(f"{i} divides → cnt = {c}." if ok else f"{i} doesn't divide."), hi=(f"{i} divide karta hai → cnt = {c}." if ok else f"{i} divide nahi karta."), title=f"i = {i}"))
s.append(step([29], name="n", ok=[0], vars={"answer": "true"}, changed=["answer"], check="cnt == 2 ✅", final=True, en="Exactly two divisors → prime (other i values skipped in the picture, all ❌).", hi="Bilkul do divisors → prime (baaki i picture me skip, sab ❌)."))
o = []; i = 2
while i * i <= n:
    o.append(step([29], name="n", vars={"i": i, "i*i": i * i}, check=f"{i*i} <= 29 · 29 % {i} = {29 % i} ❌", en=f"{i} is not a divisor.", hi=f"{i} divisor nahi.", title=f"i = {i}"))
    i += 1
o.append(step([29], name="n", ok=[0], vars={"i": 6, "answer": "true"}, changed=["answer"], check="6*6 = 36 > 29 → stop", final=True, en="No divisor up to √29 → prime.", hi="√29 tak koi divisor nahi → prime."))
DRY = {"brute": {"input": "n = 29", "steps": s}, "optimal": {"input": "n = 29", "steps": o}}
