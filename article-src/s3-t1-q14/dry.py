from dryhelp import step
A = [1, -1, 5, -2, 3]; k = 3; n = len(A); D = {}; inp = "a = [1, -1, 5, -2, 3], k = 3"
st = []; best = 0
for i in range(n):
    s = 0
    for j in range(i, n):
        s += A[j]; hit = s == k; old = best
        if hit: best = max(best, j-i+1)
        st.append(step(A, name="a", ptr={"i": i, "j": j}, hl=list(range(i, j+1)), vars={"sum": s, "len": best}, changed=(["len"] if best != old else None), check=f"sum(a[{i}..{j}]) = {s} " + ("== 3 ✅" if hit else "≠ 3"),
                       en=(f"Hit! length {j-i+1}" + (" → new best." if best != old else ", not longer.") if hit else "Not k."), hi=(f"Mil gaya! length {j-i+1}" + (" → naya best." if best != old else ", lamba nahi.") if hit else "k nahi."), title=f"i={i}, j={j}"))
st.append(step(A, name="a", ok=[0, 1, 2, 3], vars={"answer": best}, changed=["answer"], final=True, en="Longest = a[0..3] = [1, -1, 5, -2] → 4.", hi="Sabse lamba = a[0..3] = [1, -1, 5, -2] → 4."))
D["brute"] = {"input": inp, "steps": st}
st = []; mp = {}; s = 0; best = 0
for i in range(n):
    s += A[i]; ne = []; nh = []; old = best; chk = []
    if s == k:
        best = max(best, i+1); ne.append(f"sum == k → whole prefix a[0..{i}], len {i+1}"); nh.append(f"sum == k → poora prefix a[0..{i}], len {i+1}"); chk.append("sum == k ✅")
    rem = s - k
    if rem in mp:
        L = i - mp[rem]; best = max(best, L); ne.append(f"rem {rem} first seen at {mp[rem]} → a[{mp[rem]+1}..{i}], len {L}"); nh.append(f"rem {rem} pehli baar index {mp[rem]} pe → a[{mp[rem]+1}..{i}], len {L}"); chk.append(f"rem={rem} in map ✅")
    else:
        chk.append(f"rem={rem} in map ❌")
    stored = s not in mp
    if stored: mp[s] = i
    st.append(step(A, name="a", ptr={"i": i}, hl=[i], vars={"sum": s, "maxLen": best, "map": "{" + ", ".join(f"{a}:{b}" for a, b in mp.items()) + "}"}, changed=["sum"] + (["map"] if stored else []) + (["maxLen"] if best != old else []), check=" · ".join(chk),
                   en=("; ".join(ne) + "." if ne else "No subarray ending here sums to k.") + (f" Store {s} → {i}." if stored else f" {s} already stored, keep the first index."),
                   hi=("; ".join(nh) + "." if nh else "Yahan khatam hone wala koi subarray k nahi.") + (f" {s} → {i} store." if stored else f" {s} pehle se hai, pehla index hi rakho."), title=f"i = {i}"))
st.append(step(A, name="a", ok=[0, 1, 2, 3], vars={"answer": best}, changed=["answer"], final=True, en="Return 4.", hi="4 return karo."))
D["optimal"] = {"input": inp, "steps": st}
DRY = D
