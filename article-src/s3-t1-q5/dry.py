from dryhelp import step, arr
A = [1, 2, 3, 4, 5]; n = len(A); D = {}
st = []; T = ["_"] * n
for i in range(1, n):
    T[i-1] = A[i]
    st.append(step(arrays=[arr(A, "arr", ptr={"i": i}, hl=[i]), arr(T, "temp", hl=[i-1])], en=f"temp[{i-1}] = arr[{i}] = {A[i]}.", hi=f"temp[{i-1}] = arr[{i}] = {A[i]}.", title=f"i = {i}"))
T[n-1] = A[0]
st.append(step(arrays=[arr(A, "arr", hl=[0]), arr(T, "temp", hl=[n-1])], en="temp[n-1] = arr[0] = 1.", hi="temp[n-1] = arr[0] = 1.", title={"en": "Last slot", "hi": "Last slot"}))
st.append(step(T, ok=list(range(n)), final=True, en="Copy temp back → [2, 3, 4, 5, 1].", hi="temp wapas copy → [2, 3, 4, 5, 1]."))
D["brute"] = {"input": "arr = [1, 2, 3, 4, 5]", "steps": st}
st = []; a = A[:]; first = a[0]
st.append(step(a, ptr={"0": 0}, hl=[0], vars={"first": first}, changed=["first"], en="Save `first = arr[0] = 1` before it gets overwritten.", hi="`first = arr[0] = 1` save karo, warna overwrite ho jayega.", title={"en": "Save", "hi": "Save"}))
for i in range(1, n):
    a[i-1] = a[i]
    st.append(step(a, ptr={"i-1": i-1, "i": i}, hl=[i-1], vars={"first": first}, check=f"arr[{i-1}] = arr[{i}] = {a[i]}", en=f"Shift {a[i]} one place left.", hi=f"{a[i]} ko ek jagah left shift karo.", title=f"i = {i}"))
a[n-1] = first
st.append(step(a, ok=list(range(n)), hl=[n-1], vars={"first": first}, check="arr[4] = first = 1", final=True, en="Put `first` at the end → [2, 3, 4, 5, 1].", hi="`first` ko end pe rakho → [2, 3, 4, 5, 1]."))
D["optimal"] = {"input": "arr = [1, 2, 3, 4, 5]", "steps": st}
DRY = D
