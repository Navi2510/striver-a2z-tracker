from dryhelp import step
A = [1, 2, 4, 7, 7, 5]
n = len(A)
D = {}
# ---- brute ----
s = sorted(A); st = []
st.append(step(A, en="Original array.", hi="Original array.", title={"en": "Start", "hi": "Start"}))
st.append(step(s, ptr={"n-1": n-1}, hl=[n-1], vars={"largest": s[-1]}, changed=["largest"],
               en="After sorting, `largest = arr[n-1] = 7`.", hi="Sort ke baad `largest = arr[n-1] = 7`.", title={"en": "Sorted", "hi": "Sorted"}))
for i in range(n-2, -1, -1):
    if s[i] != s[-1]:
        st.append(step(s, ptr={"i": i}, hl=[i], vars={"largest": s[-1]}, check=f"arr[{i}]={s[i]} != {s[-1]} ✅",
                       en=f"Different from largest — this is the answer.", hi="Largest se alag hai — yahi answer hai.", title=f"i = {i}"))
        ans = s[i]; break
    st.append(step(s, ptr={"i": i}, hl=[i], vars={"largest": s[-1]}, check=f"arr[{i}]={s[i]} != {s[-1]} ❌",
                   en="Same as largest (duplicate) — keep walking left.", hi="Largest ke barabar (duplicate) — left chalte raho.", title=f"i = {i}"))
st.append(step(s, ok=[s.index(ans)], vars={"answer": ans}, changed=["answer"], final=True, en=f"Return {ans}.", hi=f"{ans} return karo."))
D["brute"] = {"input": "arr = [1, 2, 4, 7, 7, 5]", "steps": st}
# ---- better ----
st = []; lg = A[0]
st.append(step(A, ptr={"i": 0}, hl=[0], vars={"largest": lg}, changed=["largest"], en="Pass 1 starts: `largest = arr[0]`.", hi="Pass 1 shuru: `largest = arr[0]`.", title={"en": "Pass 1 · init", "hi": "Pass 1 · init"}))
for i in range(1, n):
    if A[i] > lg:
        lg = A[i]; st.append(step(A, ptr={"i": i}, hl=[i], vars={"largest": lg}, changed=["largest"],
                                  en=f"{A[i]} is bigger → largest = {lg}.", hi=f"{A[i]} bada hai → largest = {lg}.", title=f"Pass 1 · i = {i}"))
    else:
        st.append(step(A, ptr={"i": i}, hl=[i], vars={"largest": lg}, en=f"{A[i]} is not bigger, skip.", hi=f"{A[i]} bada nahi, skip.", title=f"Pass 1 · i = {i}"))
# fix checks for pass1 (simple and explicit)
lg2 = A[0]
for k, i in enumerate(range(1, n), start=1):
    st[k]["check"] = f"arr[{i}]={A[i]} > largest={lg2} " + ("✅" if A[i] > lg2 else "❌")
    lg2 = max(lg2, A[i])
sec = -1
for i in range(n):
    ok = A[i] > sec and A[i] != lg
    chk = f"{A[i]} > {sec} && {A[i]} != {lg} " + ("✅" if ok else "❌")
    old = sec
    if ok: sec = A[i]
    if ok:
        en, hi = f"Not the largest and bigger than {old} → second = {sec}.", f"Largest nahi hai aur {old} se bada → second = {sec}."
    elif A[i] == lg:
        en, hi = "Equal to largest — ignore.", "Largest ke barabar — ignore."
    else:
        en, hi = f"Not bigger than second = {sec}, skip.", f"second = {sec} se bada nahi, skip."
    st.append(step(A, ptr={"i": i}, hl=[i], vars={"largest": lg, "second": sec}, changed=["second"] if ok else None, check=chk, en=en, hi=hi, title=f"Pass 2 · i = {i}"))
st.append(step(A, ok=[A.index(sec)], vars={"answer": sec}, changed=["answer"], final=True, en=f"Return second = {sec}.", hi=f"second = {sec} return karo."))
D["better"] = {"input": "arr = [1, 2, 4, 7, 7, 5]", "steps": st}
# ---- optimal ----
st = []; lg, sec = A[0], -1
st.append(step(A, ptr={"i": 0}, hl=[0], vars={"largest": lg, "second": sec}, changed=["largest", "second"], en="`largest = arr[0]`, `second = -1`.", hi="`largest = arr[0]`, `second = -1`.", title={"en": "Init", "hi": "Init"}))
for i in range(1, n):
    x = A[i]
    if x > lg:
        chk = f"{x} > largest={lg} ✅"; en = f"New champion: second = {lg} (old largest), largest = {x}."; hi = f"Naya champion: second = {lg} (purana largest), largest = {x}."
        sec, lg = lg, x; ch = ["largest", "second"]
    elif x < lg and x > sec:
        chk = f"{x} > {lg} ❌ · {x} < {lg} && {x} > {sec} ✅"; en = f"Between second and largest → second = {x}."; hi = f"second aur largest ke beech → second = {x}."
        sec = x; ch = ["second"]
    else:
        chk = f"{x} > {lg} ❌ · {x} < {lg} ❌"; en = "Equal to largest — ignore."; hi = "Largest ke barabar — ignore."; ch = None
    st.append(step(A, ptr={"i": i}, hl=[i], vars={"largest": lg, "second": sec}, changed=ch, check=chk, en=en, hi=hi, title=f"i = {i}"))
st.append(step(A, ok=[A.index(sec)], vars={"answer": sec}, changed=["answer"], final=True, en=f"Return second = {sec}.", hi=f"second = {sec} return karo."))
D["optimal"] = {"input": "arr = [1, 2, 4, 7, 7, 5]", "steps": st}
DRY = D
