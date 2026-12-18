from dryhelp import step, arr
A = [1, 2, 3, 4, 5, 6, 7]; n = len(A); d = 3; D = {}
inp = "arr = [1, 2, 3, 4, 5, 6, 7], d = 3"
st = []; a = A[:]
st.append(step(a, ptr={"d": d}, dim=None, vars={"d": d}, en="d = 3 % 7 = 3. We'll rotate by one, three times.", hi="d = 3 % 7 = 3. Ek se rotate, teen baar.", title={"en": "Start", "hi": "Start"}))
for r in range(d):
    a = a[1:] + a[:1]
    st.append(step(a, hl=[n-1], vars={"round": r+1}, changed=["round"], en=f"Round {r+1}: {a[-1]} went to the back.", hi=f"Round {r+1}: {a[-1]} peeche chala gaya.", title=f"round {r+1}"))
st.append(step(a, ok=list(range(n)), final=True, en=f"Result {a}.", hi=f"Result {a}."))
D["brute"] = {"input": inp, "steps": st}
st = []; a = A[:]; T = a[:d]
st.append(step(arrays=[arr(a, "arr", hl=list(range(d))), arr(T, "temp", ok=list(range(d)))], en="Save the first d = 3 elements in temp.", hi="Pehle d = 3 elements temp me save karo.", title={"en": "Save", "hi": "Save"}))
for i in range(d, n):
    a[i-d] = a[i]
    st.append(step(arrays=[arr(a, "arr", ptr={"i-d": i-d, "i": i}, hl=[i-d]), arr(T, "temp")], check=f"arr[{i-d}] = arr[{i}] = {a[i]}", en=f"Jump {a[i]} left by 3.", hi=f"{a[i]} ko 3 jagah left jump karao.", title=f"i = {i}"))
for i in range(d):
    a[n-d+i] = T[i]
    st.append(step(arrays=[arr(a, "arr", ptr={"n-d+i": n-d+i}, hl=[n-d+i]), arr(T, "temp", hl=[i])], check=f"arr[{n-d+i}] = temp[{i}] = {T[i]}", en=f"Paste temp[{i}] at the back.", hi=f"temp[{i}] peeche chipkao.", title=f"paste i = {i}"))
st.append(step(a, ok=list(range(n)), final=True, en=f"Result {a}.", hi=f"Result {a}."))
D["better"] = {"input": inp, "steps": st}
st = []; a = A[:]
def rev(l, r, label_en, label_hi):
    global a
    st.append(step(a, ptr={"l": l, "r": r}, hl=list(range(l, r+1)), en=f"{label_en}: reverse index {l}..{r}.", hi=f"{label_hi}: index {l}..{r} reverse karo.", title={"en": label_en, "hi": label_hi}))
    while l < r:
        a[l], a[r] = a[r], a[l]
        st.append(step(a, ptr={"l": l, "r": r}, hl=[l, r], check=f"swap(arr[{l}], arr[{r}])", en=f"Swap {a[r]} ↔ {a[l]}.", hi=f"{a[r]} ↔ {a[l]} swap.", title={"en": label_en + " · swap", "hi": label_hi + " · swap"}))
        l += 1; r -= 1
rev(0, d-1, "Reverse first d", "Pehle d reverse")
rev(d, n-1, "Reverse the rest", "Baaki reverse")
st.append(step(a, ptr={"d": d}, en=f"Both blocks reversed: {a}.", hi=f"Dono blocks ulte: {a}.", title={"en": "After 2 reversals", "hi": "2 reversals ke baad"}))
rev(0, n-1, "Reverse all", "Sab reverse")
st.append(step(a, ok=list(range(n)), final=True, en=f"Result {a} ✅", hi=f"Result {a} ✅"))
D["optimal"] = {"input": inp, "steps": st}
DRY = D
