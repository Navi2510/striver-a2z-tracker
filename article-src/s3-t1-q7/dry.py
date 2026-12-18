from dryhelp import step, arr
A = [1, 0, 2, 3, 0, 4]; n = len(A); D = {}
inp = "nums = [1, 0, 2, 3, 0, 4]"
st = []; T = []
for i, x in enumerate(A):
    if x: T.append(x)
    st.append(step(arrays=[arr(A, "nums", ptr={"i": i}, hl=[i]), arr(T if T else ["∅"], "temp", ok=[len(T)-1] if x else None)],
                   check=f"nums[{i}]={x} != 0 " + ("✅" if x else "❌"), en=(f"Non-zero → add {x} to temp." if x else "Zero → skip."), hi=(f"Non-zero → {x} temp me daalo." if x else "Zero → skip."), title=f"i = {i}"))
out = T + [0] * (n - len(T))
st.append(step(arrays=[arr(out, "nums", ok=list(range(len(T))), dim=list(range(len(T), n)))], vars={"size": len(T)}, en=f"Write temp to the front, fill index {len(T)}..{n-1} with 0.", hi=f"temp aage likho, index {len(T)}..{n-1} me 0 bharo.", title={"en": "Write back", "hi": "Wapas likho"}))
st.append(step(out, name="nums", ok=list(range(n)), final=True, en=f"Result {out}.", hi=f"Result {out}."))
D["brute"] = {"input": inp, "steps": st}
st = []; a = A[:]
j = a.index(0)
st.append(step(a, name="nums", ptr={"j": j}, hl=[j], vars={"j": j}, changed=["j"], en=f"First zero is at index {j} → j = {j}.", hi=f"Pehla zero index {j} pe → j = {j}.", title={"en": "Find first zero", "hi": "Pehla zero"}))
for i in range(j+1, n):
    if a[i] != 0:
        chk = f"nums[{i}]={a[i]} != 0 ✅ → swap(nums[{i}], nums[{j}])"
        a[i], a[j] = a[j], a[i]; j += 1
        st.append(step(a, name="nums", ptr={"j": j, "i": i}, hl=[j-1], ok=list(range(j-1)), vars={"j": j}, changed=["j"], check=chk,
                       en=f"Swap {a[j-1]} into the hole, j moves to {j}.", hi=f"{a[j-1]} ko gaddhe me swap, j = {j}.", title=f"i = {i}"))
    else:
        st.append(step(a, name="nums", ptr={"j": j, "i": i}, hl=[i], ok=list(range(j)), vars={"j": j}, check=f"nums[{i}]=0 != 0 ❌", en="Zero → skip.", hi="Zero → skip.", title=f"i = {i}"))
st.append(step(a, name="nums", ok=list(range(n)), final=True, en=f"Result {a}.", hi=f"Result {a}."))
D["optimal"] = {"input": inp, "steps": st}
DRY = D
