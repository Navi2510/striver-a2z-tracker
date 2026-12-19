from dryhelp import step, arr
S, T = "foo", "bar"
o = []; ls = {}; lt = {}
for i in range(3):
    a, bb = S[i], T[i]; va, vb = ls.get(a, 0), lt.get(bb, 0); ok = va == vb
    o.append(step(arrays=[arr(list(S), "s", ptr={"i": i}, hl=[i] if not ok else None, ok=[i] if ok else None), arr(list(T), "t", ptr={"i": i}, hl=[i] if not ok else None, ok=[i] if ok else None)], vars={f"lastS[{a}]": va, f"lastT[{bb}]": vb}, check=(f"{va} == {vb} ✅ → set both to {i+1}" if ok else f"{va} != {vb} ❌ → not isomorphic"), en="Compare histories.", hi="History compare.", title=f"i = {i}"))
    if not ok: break
    ls[a] = lt[bb] = i + 1
o.append(step(arrays=[arr(list(S), "s"), arr(list(T), "t")], vars={"answer": "false"}, final=True, en="'o' was seen before, 'r' was not.", hi="'o' pehle dikha tha, 'r' nahi."))
b = []
for i in range(3):
    for j in range(i + 1, 3):
        x, y = S[i] == S[j], T[i] == T[j]
        b.append(step(arrays=[arr(list(S), "s", hl=[i, j]), arr(list(T), "t", hl=[i, j])], check=f"s: {S[i]}=={S[j]}? {x}; t: {T[i]}=={T[j]}? {y}" + ("" if x == y else " ❌"), en="Pair check.", hi="Pair check.", title=f"i={i}, j={j}"))
        if x != y: break
    else: continue
    break
b.append(step(arrays=[arr(list(S), "s"), arr(list(T), "t")], vars={"answer": "false"}, final=True, en="Mismatch at (1, 2).", hi="(1, 2) pe mismatch."))
I = 's = "foo", t = "bar"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
