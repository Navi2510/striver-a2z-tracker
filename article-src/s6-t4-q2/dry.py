from dryhelp import step, ll, arr
A = [1, 2, 4, 5, 6, 8, 9]; T = 7
d = lambda **k: ll(A, link="d", **k)
b = []; ans = []
for i in range(len(A)):
    for j in range(i + 1, len(A)):
        s = A[i] + A[j]
        if s == T: ans.append(f"({A[i]},{A[j]})")
        if s >= T:
            b.append(step(arrays=[d(ptr={"a": i, "b": j}, ok=[i, j] if s == T else None, hl=None if s == T else [i, j]), arr(ans or ["∅"], "pairs")], check=f"{A[i]} + {A[j]} = {s}" + (" ✅" if s == T else " > 7 → break"), en="Pair found." if s == T else "Too big, stop inner loop.", hi="Pair mila." if s == T else "Bahut bada, inner loop stop.", title=f"a = {A[i]}"))
            if s > T: break
    if A[i] * 2 >= T: break
b.append(step(arrays=[arr(ans, "pairs")], final=True, en="(1, 6), (2, 5)", hi="(1, 6), (2, 5)"))
o = []; l, r = 0, len(A) - 1; ans = []
while A[l] < A[r]:
    s = A[l] + A[r]
    if s == T:
        ans.append(f"({A[l]},{A[r]})"); msg = "match → record, move both"; ok = [l, r]
    elif s < T: msg = "< 7 → left forward"; ok = None
    else: msg = "> 7 → right backward"; ok = None
    o.append(step(arrays=[d(ptr={"left": l, "right": r}, ok=ok), arr(ans or ["∅"], "pairs")], vars={"sum": s}, check=f"{A[l]} + {A[r]} = {s} {msg}", en="Compare the sum with 7.", hi="Sum ko 7 se compare.", title=f"L={A[l]} R={A[r]}"))
    if s == T: l += 1; r -= 1
    elif s < T: l += 1
    else: r -= 1
o.append(step(arrays=[d(ptr={"left": l, "right": r}), arr(ans, "pairs")], final=True, check=f"left {A[l]} ≥ right {A[r]} → stop", en="(1, 6), (2, 5)", hi="(1, 6), (2, 5)"))
DRY = {"brute": {"input": "1 ⇄ 2 ⇄ 4 ⇄ 5 ⇄ 6 ⇄ 8 ⇄ 9, target = 7", "steps": b}, "optimal": {"input": "1 ⇄ 2 ⇄ 4 ⇄ 5 ⇄ 6 ⇄ 8 ⇄ 9, target = 7", "steps": o}}
