from dryhelp import step
A = [3, 1, 2, 4]; k = 6; b = []; cnt = 0
for i in range(4):
    s = 0
    for j in range(i, 4):
        s += A[j]; hit = s == k
        if hit: cnt += 1
        b.append(step(A, ptr={"i": i, "j": j}, hl=list(range(i, j + 1)), vars={"sum": s, "cnt": cnt}, changed=["cnt"] if hit else None, check=f"sum = {s} " + ("== 6 ✅" if hit else "≠ 6"), en=("Count it." if hit else "No."), hi=("Gino." if hit else "Nahi."), title=f"i={i}, j={j}"))
b.append(step(A, vars={"answer": cnt}, final=True, en="Return 2.", hi="2 return."))
o = [step(A, vars={"freq": "{0:1}", "preSum": 0, "cnt": 0}, en="Seed: the empty prefix has sum 0.", hi="Seed: khali prefix ka sum 0.", title="init")]; f = {0: 1}; p = 0; cnt = 0
for i, x in enumerate(A):
    p += x; add = f.get(p - k, 0); cnt += add; f[p] = f.get(p, 0) + 1
    o.append(step(A, ptr={"i": i}, hl=[i], vars={"preSum": p, "need": p - k, "cnt": cnt, "freq": "{" + ", ".join(f"{a}:{v}" for a, v in f.items()) + "}"}, changed=["cnt"] if add else ["freq"], check=f"freq[{p}-6 = {p-k}] = {add}", en=(f"{add} earlier prefix(es) → {add} new subarray(s) ending here." if add else "No earlier prefix matches."), hi=(f"{add} pehle ke prefix → yahan khatam hone wale {add} naye subarray." if add else "Koi pehle ka prefix match nahi."), title=f"i = {i}"))
o.append(step(A, vars={"answer": cnt}, final=True, en="Return 2.", hi="2 return."))
I = "nums = [3, 1, 2, 4], k = 6"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
