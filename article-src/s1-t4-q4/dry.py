from dryhelp import step
a, b = 20, 15; s = []; g = 1
for i in range(1, min(a, b)+1):
    ok = a % i == 0 and b % i == 0
    if ok: g = i
    if ok or i in (2, 3, 4, 6, 15):
        s.append(step([a, b], name="a,b", vars={"i": i, "g": g}, changed=["g"] if ok else None, check=f"{a}%{i}={a%i}, {b}%{i}={b%i} " + ("✅" if ok else "❌"), en=(f"{i} divides both → g = {i}." if ok else f"{i} doesn't divide both."), hi=(f"{i} dono ko divide karta hai → g = {i}." if ok else f"{i} dono ko divide nahi karta."), title=f"i = {i}"))
s.append(step([a, b], name="a,b", vars={"answer": g}, changed=["answer"], check="loop ended at 15 (7..14 all ❌)", final=True, en="Last common divisor = 5.", hi="Aakhri common divisor = 5."))
t = []
for i in range(min(a, b), 0, -1):
    ok = a % i == 0 and b % i == 0
    if ok or i >= 13 or i <= 6:
        t.append(step([a, b], name="a,b", vars={"i": i}, check=f"{a}%{i}={a%i}, {b}%{i}={b%i} " + ("✅" if ok else "❌"), en=("First hit from the top → return." if ok else "Not common, go down."), hi=("Upar se pehla hit → return." if ok else "Common nahi, neeche jao."), title=f"i = {i}"))
    if ok: break
t.append(step([a, b], name="a,b", vars={"answer": 5}, changed=["answer"], final=True, en="Return 5 (skipped 7..12 here, all ❌).", hi="5 return (yahan 7..12 skip kiye, sab ❌)."))
o = []
while a > 0 and b > 0:
    if a > b:
        na = a % b; o.append(step([na, b], name="a,b", hl=[0], vars={"a": na, "b": b}, changed=["a"], check=f"{a} > {b} → a = {a} % {b} = {na}", en=f"a becomes {na}.", hi=f"a = {na}.", title=f"gcd({a}, {b})")); a = na
    else:
        nb = b % a; o.append(step([a, nb], name="a,b", hl=[1], vars={"a": a, "b": nb}, changed=["b"], check=f"{a} <= {b} → b = {b} % {a} = {nb}", en=f"b becomes {nb}.", hi=f"b = {nb}.", title=f"gcd({a}, {b})")); b = nb
o.append(step([a, b], name="a,b", ok=[0], vars={"answer": a or b}, changed=["answer"], check="b == 0 → stop", final=True, en="b is 0, so gcd = a = 5.", hi="b 0 ho gaya, isliye gcd = a = 5."))
DRY = {"brute": {"input": "a = 20, b = 15", "steps": s}, "better": {"input": "a = 20, b = 15", "steps": t}, "optimal": {"input": "a = 20, b = 15", "steps": o}}
