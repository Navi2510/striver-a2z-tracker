from dryhelp import step, arr
A = [4, 1, 2, 1, 2]; D = {}; inp = "nums = [4, 1, 2, 1, 2]"
B = [1, 2, 1, 4, 2]   # single element not first, so the scan is visible
st = []
for i in range(len(B)):
    cnt = 0
    for j in range(len(B)):
        if B[j] == B[i]: cnt += 1
    st.append(step(B, name="nums", ptr={"i": i}, hl=[i], ok=[j for j in range(len(B)) if B[j] == B[i] and j != i], vars={"cnt": cnt}, changed=["cnt"], check=f"count({B[i]}) = {cnt} " + ("== 1 ✅" if cnt == 1 else "≠ 1 ❌"),
                   en=(f"{B[i]} appears once → answer." if cnt == 1 else f"{B[i]} appears {cnt} times."), hi=(f"{B[i]} ek baar aata hai → answer." if cnt == 1 else f"{B[i]} {cnt} baar aata hai."), title=f"i = {i}"))
    if cnt == 1: break
st.append(step(B, name="nums", ok=[3], vars={"answer": 4}, changed=["answer"], final=True, en="Return 4.", hi="4 return karo."))
D["brute"] = {"input": "nums = [1, 2, 1, 4, 2]", "steps": st}
st = []; f = {}
for i, x in enumerate(A):
    f[x] = f.get(x, 0) + 1
    st.append(step(A, name="nums", ptr={"i": i}, hl=[i], vars={f"freq[{k}]": v for k, v in f.items()}, changed=[f"freq[{x}]"], check=f"freq[{x}]++ → {f[x]}", en=f"Count {x}.", hi=f"{x} gino.", title=f"i = {i}"))
st.append(step(A, name="nums", ok=[0], vars={f"freq[{k}]": v for k, v in f.items()}, changed=["freq[4]"], check="freq[4] == 1 ✅", final=True, en="Key 4 has count 1 → return 4.", hi="Key 4 ka count 1 → 4 return."))
D["better"] = {"input": inp, "steps": st}
st = []; xr = 0
st.append(step(A, name="nums", vars={"xr": "0 (000)"}, en="Start with 0.", hi="0 se start.", title={"en": "Init", "hi": "Init"}))
for i, x in enumerate(A):
    old = xr; xr ^= x
    st.append(step(A, name="nums", ptr={"i": i}, hl=[i], vars={"xr": f"{xr} ({xr:03b})"}, changed=["xr"], check=f"{old:03b} ^ {x:03b} = {xr:03b}", en=f"xr = {old} ^ {x} = {xr}.", hi=f"xr = {old} ^ {x} = {xr}.", title=f"i = {i}"))
st.append(step(A, name="nums", ok=[0], vars={"answer": xr}, changed=["answer"], final=True, en="1s and 2s cancelled → 4.", hi="1 aur 2 cancel → 4."))
D["optimal"] = {"input": inp, "steps": st}
DRY = D
