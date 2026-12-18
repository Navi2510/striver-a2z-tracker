from dryhelp import step, arr
N = 5; a = [1, 2, 4, 5]; D = {}
inp = "N = 5, a = [1, 2, 4, 5]"
st = []
for x in range(1, N+1):
    if x in a:
        k = a.index(x)
        st.append(step(a, name="a", ptr={"j": k}, hl=[k], vars={"x": x}, changed=["x"], check=f"search {x} → found at {k} ✅", en=f"{x} is present.", hi=f"{x} present hai.", title=f"x = {x}"))
    else:
        st.append(step(a, name="a", dim=list(range(len(a))), vars={"x": x}, changed=["x"], check=f"search {x} → scanned all, not found ❌", en=f"{x} is nowhere → it's missing.", hi=f"{x} kahin nahi → yahi missing hai.", title=f"x = {x}"))
        break
st.append(step(a, name="a", vars={"answer": 3}, changed=["answer"], final=True, en="Return 3.", hi="3 return karo."))
D["brute"] = {"input": inp, "steps": st}
st = []; h = [0]*(N+1)
st.append(step(arrays=[arr(a, "a"), arr(h, "hash", dim=[0])], en="hash[0..5] all 0 (index 0 unused).", hi="hash[0..5] sab 0 (index 0 use nahi hota).", title={"en": "Init", "hi": "Init"}))
for i, v in enumerate(a):
    h[v] = 1
    st.append(step(arrays=[arr(a, "a", ptr={"i": i}, hl=[i]), arr(h, "hash", hl=[v], ok=[k for k in range(1, N+1) if h[k] and k != v], dim=[0])], check=f"hash[{v}] = 1", en=f"Mark {v} present.", hi=f"{v} ko present mark karo.", title=f"mark a[{i}]"))
st.append(step(arrays=[arr(h, "hash", ptr={"x": 3}, hl=[3], ok=[1, 2, 4, 5], dim=[0])], check="hash[3] == 0 ✅", en="x = 3 has no mark → missing.", hi="x = 3 pe mark nahi → missing.", title={"en": "Find the 0", "hi": "0 dhoondo"}))
st.append(step(a, name="a", vars={"answer": 3}, changed=["answer"], final=True, en="Return 3.", hi="3 return karo."))
D["better"] = {"input": inp, "steps": st}
st = []; s = 0
st.append(step(a, name="a", vars={"expected": 15, "actual": 0}, changed=["expected"], check="expected = 5 × 6 / 2 = 15", en="Sum of 1..5 should be 15.", hi="1..5 ka sum 15 hona chahiye.", title={"en": "Formula", "hi": "Formula"}))
for i, v in enumerate(a):
    s += v
    st.append(step(a, name="a", ptr={"i": i}, hl=[i], vars={"expected": 15, "actual": s}, changed=["actual"], check=f"actual += {v}", en=f"Running sum = {s}.", hi=f"Ab tak sum = {s}.", title=f"i = {i}"))
st.append(step(a, name="a", vars={"answer": 15 - s}, changed=["answer"], final=True, check=f"15 − {s} = {15 - s}", en="Return 3.", hi="3 return karo."))
D["optimalSum"] = {"input": inp, "steps": st}
st = []; x1 = x2 = 0
st.append(step(a, name="a", vars={"xor1": 0, "xor2": 0}, en="Both start at 0.", hi="Dono 0 se start.", title={"en": "Init", "hi": "Init"}))
for i in range(N-1):
    x2 ^= a[i]; x1 ^= (i+1)
    st.append(step(a, name="a", ptr={"i": i}, hl=[i], vars={"xor1": x1, "xor2": x2}, changed=["xor1", "xor2"], check=f"xor2 ^= {a[i]} → {x2} · xor1 ^= {i+1} → {x1}", en=f"Fold in a[{i}] = {a[i]} and the number {i+1}.", hi=f"a[{i}] = {a[i]} aur number {i+1} XOR me jodo.", title=f"i = {i}"))
x1 ^= N
st.append(step(a, name="a", vars={"xor1": x1, "xor2": x2}, changed=["xor1"], check=f"xor1 ^= {N} → {x1}", en="Add N itself: xor1 = 1^2^3^4^5.", hi="N bhi jodo: xor1 = 1^2^3^4^5.", title={"en": "Add N", "hi": "N jodo"}))
st.append(step(a, name="a", vars={"answer": x1 ^ x2}, changed=["answer"], final=True, check=f"{x1} ^ {x2} = {x1 ^ x2}", en="Everything cancels except 3.", hi="3 ke alawa sab cancel."))
D["optimalXor"] = {"input": inp, "steps": st}
DRY = D
