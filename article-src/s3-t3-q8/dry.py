from dryhelp import step, arr
a = [1, 4, 8, 10]; b = [2, 3, 9]
bs = [step(arrays=[arr(a, "a"), arr(b, "b"), arr(sorted(a + b), "c", ok=list(range(7)))], en="Merge into c.", hi="c me merge.", title="merge"),
      step(arrays=[arr([1, 2, 3, 4], "a", ok=[0,1,2,3]), arr([8, 9, 10], "b", ok=[0,1,2])], final=True, en="First 4 → a, rest → b.", hi="Pehle 4 → a, baaki → b.")]
A, Bb = a[:], b[:]; o1 = []; l, r = 3, 0
while l >= 0 and r < 3:
    if A[l] > Bb[r]:
        x, y = A[l], Bb[r]; A[l], Bb[r] = Bb[r], A[l]
        o1.append(step(arrays=[arr(A, "a", ptr={"left": l}, hl=[l]), arr(Bb, "b", ptr={"right": r}, hl=[r])], check=f"{x} > {y} → swap", en="Wrong sides → swap.", hi="Galat taraf → swap.", title=f"left={l}, right={r}")); l -= 1; r += 1
    else:
        o1.append(step(arrays=[arr(A, "a", ptr={"left": l}), arr(Bb, "b", ptr={"right": r})], check=f"{A[l]} > {Bb[r]} ❌ → stop", en="Everything is on the right side now.", hi="Ab sab sahi taraf.", title=f"left={l}, right={r}")); break
A.sort(); Bb.sort()
o1.append(step(arrays=[arr(A, "a", ok=[0,1,2,3]), arr(Bb, "b", ok=[0,1,2])], final=True, check="sort(a), sort(b)", en="Sort both.", hi="Dono sort."))
C = a + b; n = 4; L = 7; o2 = []; gap = L // 2 + L % 2
o2.append(step(arrays=[arr(C[:4], "a"), arr(C[4:], "b")], vars={"len": 7, "gap": gap}, check="gap = 7/2 + 7%2 = 3 + 1 = 4", en="Start gap = ceil(7/2) = 4.", hi="Shuru gap = ceil(7/2) = 4.", title="init"))
while gap > 0:
    lf, rt = 0, gap
    while rt < L:
        sw = C[lf] > C[rt]
        if sw: C[lf], C[rt] = C[rt], C[lf]
        hl_a = [i for i in (lf, rt) if i < 4]; hl_b = [i - 4 for i in (lf, rt) if i >= 4]
        o2.append(step(arrays=[arr(C[:4], "a", hl=hl_a), arr(C[4:], "b", hl=hl_b)], vars={"gap": gap}, check=f"idx {lf} vs {rt}: " + ("swap" if sw else "ok"), en=("Out of order → swap." if sw else "In order."), hi=("Galat order → swap." if sw else "Order me."), title=f"gap {gap}: ({lf},{rt})"))
        lf += 1; rt += 1
    if gap == 1: break
    ng = gap // 2 + gap % 2
    o2.append(step(arrays=[arr(C[:4], "a"), arr(C[4:], "b")], vars={"gap": ng}, changed=["gap"], check=f"gap = {gap}/2 + {gap}%2 = {ng}", en="Shrink the gap.", hi="Gap chhota.", title="next gap")); gap = ng
o2.append(step(arrays=[arr(C[:4], "a", ok=[0,1,2,3]), arr(C[4:], "b", ok=[0,1,2])], final=True, en="gap 1 pass done → sorted.", hi="gap 1 pass khatam → sorted."))
I = "a = [1, 4, 8, 10], b = [2, 3, 9]"
DRY = {"brute": {"input": I, "steps": bs}, "optimal1": {"input": I, "steps": o1}, "optimal2": {"input": I, "steps": o2}}
