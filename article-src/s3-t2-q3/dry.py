from dryhelp import step
A = [2, 2, 1, 1, 1, 2, 2]; n = 7
s = [step(A, ptr={"i": 0}, hl=[k for k in range(n) if A[k] == 1], vars={"count(1)": 3}, check="3 > 3 ❌", en="1 appears 3 times — not more than n/2.", hi="1 teen baar — n/2 se zyada nahi.", title="nums[0]=2? first try 2"),
     step(A, ptr={"i": 0}, hl=[k for k in range(n) if A[k] == 2], vars={"count(2)": 4}, check="4 > 3 ✅", en="2 appears 4 times → answer.", hi="2 chaar baar → answer.", title="i = 0"),
     step(A, ok=[0, 1, 5, 6], vars={"answer": 2}, final=True, en="Return 2.", hi="2 return.")]
s = [s[1], s[2]]
h = []; f = {}
for i, x in enumerate(A):
    f[x] = f.get(x, 0) + 1
    hit = f[x] > n // 2
    h.append(step(A, ptr={"i": i}, hl=[i], vars={f"freq[{k}]": v for k, v in f.items()}, changed=[f"freq[{x}]"], check=f"freq[{x}] = {f[x]} > 3 " + ("✅" if hit else "❌"), en=("Crossed n/2 → return." if hit else f"Count {x}."), hi=("n/2 paar → return." if hit else f"{x} gino."), title=f"i = {i}"))
    if hit: break
h.append(step(A, ok=[0, 1, 5, 6], vars={"answer": 2}, final=True, en="Return 2.", hi="2 return."))
o = []; cnt = 0; el = None
for i, x in enumerate(A):
    if cnt == 0:
        el = x; cnt = 1; chk = f"cnt == 0 → el = {x}, cnt = 1"; en, hi = f"New candidate {x}.", f"Naya candidate {x}."
    elif x == el:
        cnt += 1; chk = f"{x} == el → cnt = {cnt}"; en, hi = "A vote for the candidate.", "Candidate ke liye vote."
    else:
        cnt -= 1; chk = f"{x} != el → cnt = {cnt}"; en, hi = "A vote against — cancels one.", "Virodh ka vote — ek cancel."
    o.append(step(A, ptr={"i": i}, hl=[i], vars={"el": el, "cnt": cnt}, changed=["cnt"], check=chk, en=en, hi=hi, title=f"i = {i}"))
o.append(step(A, ok=[0, 1, 5, 6], vars={"answer": el}, final=True, en="Candidate left standing: 2.", hi="Bacha hua candidate: 2."))
I = "nums = [2, 2, 1, 1, 1, 2, 2]"
DRY = {"brute": {"input": I, "steps": s}, "better": {"input": I, "steps": h}, "optimal": {"input": I, "steps": o}}
