from dryhelp import step, arr
A = [2, 6, 5, 8, 11]; t = 14; n = 5; s = []
done = False
for i in range(n):
    for j in range(i + 1, n):
        ok = A[i] + A[j] == t
        s.append(step(A, ptr={"i": i, "j": j}, hl=[i, j], check=f"{A[i]} + {A[j]} = {A[i]+A[j]} " + ("== 14 ✅" if ok else "≠ 14"), en=("Found." if ok else "Not it."), hi=("Mil gaya." if ok else "Ye nahi."), title=f"i={i}, j={j}"))
        if ok: done = True; break
    if done: break
s.append(step(A, ok=[1, 3], vars={"answer": "[1, 3]"}, final=True, en="Return [1, 3].", hi="[1, 3] return."))
h = []; mp = {}
for i, x in enumerate(A):
    need = t - x
    if need in mp:
        h.append(step(A, ptr={"i": i}, hl=[i, mp[need]], vars={"need": need, "map": str(mp)}, check=f"{need} in map ✅ (index {mp[need]})", en="Partner found earlier.", hi="Partner pehle mil chuka.", title=f"i = {i}")); break
    mp[x] = i
    h.append(step(A, ptr={"i": i}, hl=[i], vars={"need": need, "map": str(mp)}, changed=["map"], check=f"{need} in map ❌ → store {x}:{i}", en=f"Need {need}, not seen yet; store {x}.", hi=f"{need} chahiye, abhi nahi dekha; {x} store.", title=f"i = {i}"))
h.append(step(A, ok=[1, 3], vars={"answer": "[1, 3]"}, final=True, en="Return [1, 3].", hi="[1, 3] return."))
S = sorted(A); o = [step(S, name="sorted", en="Values sorted (original indices remembered: 2→0, 5→2, 6→1, 8→3, 11→4).", hi="Values sorted (original indices yaad: 2→0, 5→2, 6→1, 8→3, 11→4).", title="sort")]
l, r = 0, n - 1
while l < r:
    sm = S[l] + S[r]
    if sm == t:
        o.append(step(S, name="sorted", ptr={"left": l, "right": r}, hl=[l, r], check=f"{S[l]} + {S[r]} = 14 ✅", en="Found 6 and 8 → original indices 1 and 3.", hi="6 aur 8 mile → original indices 1 aur 3.", title=f"l={l}, r={r}")); break
    o.append(step(S, name="sorted", ptr={"left": l, "right": r}, hl=[l, r], check=f"{S[l]} + {S[r]} = {sm} " + ("< 14 → left++" if sm < t else "> 14 → right--"), en=("Too small, need bigger." if sm < t else "Too big, need smaller."), hi=("Chhota hai, bada chahiye." if sm < t else "Bada hai, chhota chahiye."), title=f"l={l}, r={r}"))
    if sm < t: l += 1
    else: r -= 1
o.append(step(A, ok=[1, 3], vars={"answer": "[1, 3]"}, final=True, en="Return [1, 3].", hi="[1, 3] return."))
I = "nums = [2, 6, 5, 8, 11], target = 14"
DRY = {"brute": {"input": I, "steps": s}, "better": {"input": I, "steps": h}, "optimal": {"input": I, "steps": o}}
