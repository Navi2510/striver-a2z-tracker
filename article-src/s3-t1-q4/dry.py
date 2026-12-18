from dryhelp import step, arr
A = [1, 1, 2, 2, 2, 3, 3]; n = len(A); D = {}
st = []; S = []
for j, x in enumerate(A):
    new = x not in S
    if new: S.append(x)
    st.append(step(arrays=[arr(A, "nums", ptr={"j": j}, hl=[j]), arr(S, "set", ok=[len(S)-1] if new else None)],
                   check=f"add {x} → " + ("new ✅" if new else "already in set ❌"),
                   en=(f"{x} added to the set." if new else f"{x} is already there, the set ignores it."),
                   hi=(f"{x} set me add hua." if new else f"{x} pehle se hai, set ignore karta hai."), title=f"insert nums[{j}]"))
out = A[:]
for k, x in enumerate(S):
    out[k] = x
    st.append(step(arrays=[arr(S, "set", hl=[k]), arr(out, "nums", ptr={"k": k}, hl=[k], ok=list(range(k)))], vars={"k": k+1}, changed=["k"],
                   en=f"Copy {x} to nums[{k}], k becomes {k+1}.", hi=f"{x} ko nums[{k}] me copy karo, k = {k+1}.", title=f"copy back · {k+1}"))
st.append(step(out, name="nums", ok=list(range(len(S))), dim=list(range(len(S), n)), vars={"k": len(S)}, final=True,
               en=f"Return k = {len(S)}. First {len(S)} slots are unique; the rest don't matter.", hi=f"k = {len(S)} return karo. Pehle {len(S)} slots unique hain; baaki se farak nahi padta."))
D["brute"] = {"input": "nums = [1, 1, 2, 2, 2, 3, 3]", "steps": st}
st = []; a = A[:]; i = 0
st.append(step(a, name="nums", ptr={"i": 0}, ok=[0], vars={"i": 0}, changed=["i"], en="`i = 0`: the first element is unique by default.", hi="`i = 0`: pehla element apne aap unique hai.", title={"en": "Init", "hi": "Init"}))
for j in range(1, n):
    if a[j] != a[i]:
        chk = f"nums[{j}]={a[j]} != nums[{i}]={a[i]} ✅"
        i += 1; a[i] = a[j]
        st.append(step(a, name="nums", ptr={"i": i, "j": j}, hl=[i], ok=list(range(i)), vars={"i": i}, changed=["i"], check=chk,
                       en=f"New value → i = {i}, nums[{i}] = {a[i]}.", hi=f"Nayi value → i = {i}, nums[{i}] = {a[i]}.", title=f"j = {j}"))
    else:
        st.append(step(a, name="nums", ptr={"i": i, "j": j}, hl=[j], ok=list(range(i+1)), vars={"i": i}, check=f"nums[{j}]={a[j]} != nums[{i}]={a[i]} ❌",
                       en="Duplicate → skip.", hi="Duplicate → skip.", title=f"j = {j}"))
st.append(step(a, name="nums", ok=list(range(i+1)), dim=list(range(i+1, n)), vars={"k": i+1}, changed=["k"], final=True,
               en=f"Return i + 1 = {i+1}. Unique part: {a[:i+1]}.", hi=f"i + 1 = {i+1} return karo. Unique hissa: {a[:i+1]}."))
D["optimal"] = {"input": "nums = [1, 1, 2, 2, 2, 3, 3]", "steps": st}
DRY = D
