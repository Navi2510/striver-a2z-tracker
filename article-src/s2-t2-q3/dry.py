from dryhelp import rec, arr
a = [5, 1, 4, 2]; s = []; st = []
for i in range(5):
    st.append(f"insert({i})")
    if i == 4:
        s.append(rec(list(st), extra=[arr(a, "arr", ok=[0, 1, 2, 3])], check="i == n ✅ return", en="Base case.", hi="Base case.", title="insert(4)")); break
    j = i
    while j > 0 and a[j - 1] > a[j]: a[j - 1], a[j] = a[j], a[j - 1]; j -= 1
    s.append(rec(list(st), extra=[arr(a, "arr", hl=[j], ok=[k for k in range(i + 1) if k != j])], check=f"placed at index {j}", en=f"arr[0..{i}] sorted.", hi=f"arr[0..{i}] sorted.", title=f"insert({i})"))
s.append(rec([], extra=[arr(a, "arr", ok=[0, 1, 2, 3])], final=True, en=f"Sorted {a}.", hi=f"Sorted {a}."))
DRY = {"optimal": {"input": "arr = [5, 1, 4, 2]", "steps": s}}
