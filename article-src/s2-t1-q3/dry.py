from dryhelp import step
a = [13, 46, 24, 52, 20, 9]; n = len(a); s = []
for i in range(1, n):
    j = i; moved = 0
    while j > 0 and a[j - 1] > a[j]:
        a[j - 1], a[j] = a[j], a[j - 1]; j -= 1; moved += 1
    s.append(step(a, ptr={"i": i, "j": j} if j != i else {"i,j": i}, hl=[j], ok=[k for k in range(i + 1) if k != j], check=(f"slid left {moved} place(s)" if moved else f"arr[{i-1}] <= arr[{i}] → stays"),
                   en=(f"Insert {a[j]} at index {j}; arr[0..{i}] is sorted." if moved else f"{a[i]} already in place; arr[0..{i}] sorted."), hi=(f"{a[j]} ko index {j} pe insert; arr[0..{i}] sorted." if moved else f"{a[i]} pehle se jagah pe; arr[0..{i}] sorted."), title=f"i = {i}"))
s.append(step(a, ok=list(range(n)), final=True, en=f"Sorted {a}.", hi=f"Sorted {a}."))
DRY = {"optimal": {"input": "arr = [13, 46, 24, 52, 20, 9]", "steps": s}}
