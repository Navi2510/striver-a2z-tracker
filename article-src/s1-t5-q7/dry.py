from dryhelp import rec, arr
a = [1, 2, 3, 4, 5]; s = []; st = []; l, r = 0, 4
while True:
    st.append(f"f({l},{r})")
    if l >= r:
        s.append(rec(st, extra=[arr(a, "arr", ptr={"l,r": l})], check=f"{l} >= {r} ✅ return", en="Pointers met → stop.", hi="Pointers mil gaye → ruk.", title=f"f({l}, {r})")); break
    a[l], a[r] = a[r], a[l]
    s.append(rec(st, extra=[arr(a, "arr", ptr={"l": l, "r": r}, hl=[l, r])], check=f"swap arr[{l}] ↔ arr[{r}]", en=f"Swap → {a}.", hi=f"Swap → {a}.", title=f"f({l}, {r})"))
    l += 1; r -= 1
s.append(rec([], extra=[arr(a, "arr", ok=list(range(5)))], final=True, en="Stack unwinds. Reversed.", hi="Stack khula. Ulta ho gaya."))
b = [1, 2, 3, 4, 5]; o = []; st = []; i = 0; n = 5
while True:
    st.append(f"f({i})")
    if i >= n // 2:
        o.append(rec(st, extra=[arr(b, "arr", ptr={"i": i})], check=f"{i} >= 5/2 = 2 ✅ return", en="Crossed the middle → stop.", hi="Middle paar → ruk.", title=f"f({i})")); break
    b[i], b[n-i-1] = b[n-i-1], b[i]
    o.append(rec(st, extra=[arr(b, "arr", ptr={"i": i, "n-i-1": n-i-1}, hl=[i, n-i-1])], check=f"swap arr[{i}] ↔ arr[{n-i-1}]", en=f"Swap → {b}.", hi=f"Swap → {b}.", title=f"f({i})"))
    i += 1
o.append(rec([], extra=[arr(b, "arr", ok=list(range(5)))], final=True, en="Reversed.", hi="Ulta ho gaya."))
DRY = {"twoPointer": {"input": "arr = [1, 2, 3, 4, 5]", "steps": s}, "onePointer": {"input": "arr = [1, 2, 3, 4, 5]", "steps": o}}
