from dryhelp import rec, arr
a = [5, 1, 4, 2]; s = []; st = []
def b(n):
    st.append(f"bubble({n})")
    if n == 1:
        s.append(rec(list(st), extra=[arr(a, "arr", ok=list(range(len(a))))], check="n == 1 ✅ return", en="Base case.", hi="Base case.", title=f"bubble({n})")); return
    sw = False
    for j in range(n - 1):
        if a[j] > a[j + 1]: a[j], a[j + 1] = a[j + 1], a[j]; sw = True
    s.append(rec(list(st), extra=[arr(a, "arr", ok=list(range(n - 1, len(a))))], check=f"one pass over arr[0..{n-1}] → max {a[n-1]} at end", en=f"Pass done; recurse on the first {n-1}.", hi=f"Pass khatam; pehle {n-1} pe recurse.", title=f"bubble({n})"))
    if not sw: return
    b(n - 1)
b(4)
s.append(rec([], extra=[arr(a, "arr", ok=[0, 1, 2, 3])], final=True, en=f"Sorted {a}.", hi=f"Sorted {a}."))
DRY = {"optimal": {"input": "arr = [5, 1, 4, 2]", "steps": s}}
