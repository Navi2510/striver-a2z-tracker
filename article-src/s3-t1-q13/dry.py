from dryhelp import step
A = [2, 3, 5, 1, 9]; k = 10; n = len(A); D = {}; inp = "a = [2, 3, 5, 1, 9], k = 10"
st = []; best = 0
for i in range(n):
    s = 0
    for j in range(i, n):
        s += A[j]; hit = s == k; old = best
        if hit: best = max(best, j-i+1)
        st.append(step(A, name="a", ptr={"i": i, "j": j}, hl=list(range(i, j+1)), vars={"sum": s, "len": best}, changed=(["len"] if best != old else None), check=f"sum(a[{i}..{j}]) = {s} " + ("== 10 ✅" if hit else "≠ 10"),
                       en=(f"Hit! length {j-i+1}" + (" → new best." if best != old else ", not longer.") if hit else "Not k."), hi=(f"Mil gaya! length {j-i+1}" + (" → naya best." if best != old else ", lamba nahi.") if hit else "k nahi."), title=f"i={i}, j={j}"))
st.append(step(A, name="a", ok=[0, 1, 2], vars={"answer": best}, changed=["answer"], final=True, en="Longest = a[0..2] = [2, 3, 5] → 3.", hi="Sabse lamba = a[0..2] = [2, 3, 5] → 3."))
D["brute"] = {"input": inp, "steps": st}
st = []; mp = {}; s = 0; best = 0
for i in range(n):
    s += A[i]; notes_en = []; notes_hi = []; old = best; chk = []
    if s == k:
        best = max(best, i+1); notes_en.append(f"sum == k → whole prefix, len {i+1}"); notes_hi.append(f"sum == k → poora prefix, len {i+1}"); chk.append("sum == k ✅")
    rem = s - k
    if rem in mp:
        L = i - mp[rem]; best = max(best, L); notes_en.append(f"rem {rem} seen at {mp[rem]} → a[{mp[rem]+1}..{i}], len {L}"); notes_hi.append(f"rem {rem} index {mp[rem]} pe mila → a[{mp[rem]+1}..{i}], len {L}"); chk.append(f"rem={rem} in map ✅")
    else:
        chk.append(f"rem={rem} in map ❌")
    if s not in mp: mp[s] = i
    st.append(step(A, name="a", ptr={"i": i}, hl=[i], vars={"sum": s, "maxLen": best, "map": "{" + ", ".join(f"{a}:{b}" for a, b in mp.items()) + "}"}, changed=["sum", "map"] + (["maxLen"] if best != old else []), check=" · ".join(chk),
                   en=("; ".join(notes_en) + "." if notes_en else "No subarray ends here with sum k.") + f" Store {s} → {mp[s]}.", hi=("; ".join(notes_hi) + "." if notes_hi else "Yahan khatam hone wala koi subarray k nahi.") + f" {s} → {mp[s]} store.", title=f"i = {i}"))
st.append(step(A, name="a", ok=[0, 1, 2], vars={"answer": best}, changed=["answer"], final=True, en="Return 3.", hi="3 return karo."))
D["better"] = {"input": inp, "steps": st}
st = []; l = r = 0; s = A[0]; best = 0
while r < n:
    while l <= r and s > k:
        st.append(step(A, name="a", ptr={"L": l, "R": r}, hl=list(range(l, r+1)), vars={"sum": s, "maxLen": best}, check=f"sum={s} > 10 → shrink", en=f"Too big: remove a[{l}] = {A[l]}.", hi=f"Bahut bada: a[{l}] = {A[l]} hatao.", title=f"shrink"))
        s -= A[l]; l += 1
    old = best
    if s == k: best = max(best, r-l+1)
    st.append(step(A, name="a", ptr={"L": l, "R": r}, hl=list(range(l, r+1)), vars={"sum": s, "maxLen": best}, changed=(["maxLen"] if best != old else None), check=f"sum={s} " + ("== 10 ✅" if s == k else ("< 10" if s < k else "> 10")),
                   en=(f"Equal → length {r-l+1}" + (" (new best)." if best != old else " (not longer).") if s == k else "Less than k → grow right."), hi=(f"Barabar → length {r-l+1}" + (" (naya best)." if best != old else " (lamba nahi).") if s == k else "k se kam → right badhao."), title=f"window [{l}..{r}]"))
    r += 1
    if r < n: s += A[r]
st.append(step(A, name="a", ok=[0, 1, 2], vars={"answer": best}, changed=["answer"], final=True, en="Right reached the end. Return 3.", hi="Right end pe pahunch gaya. 3 return karo."))
D["optimal"] = {"input": inp, "steps": st}
DRY = D
