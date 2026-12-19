from dryhelp import step
W = [3, 2, 2, 4, 1, 4]; D = 3
def dn(c):
    d, l = 1, 0
    for w in W:
        if l + w > c: d += 1; l = w
        else: l += w
    return d
LO, HI = 4, 16
V = list(range(LO, HI + 1))
def ok(x): return dn(x) <= D
def txt(x): return f"days needed = {dn(x)} <= 3"
def IX(i): return i - LO
o = []; lo, hi, ans = LO, HI, -1
while lo <= hi:
    m = lo + (hi - lo) // 2; dim = [IX(i) for i in V if i < lo or i > hi]; g = ok(m)
    if True:
        mv = ("high", f"{hi} → {m-1}") if g else ("low", f"{lo} → {m+1}")
    else:
        mv = ("low", f"{lo} → {m+1}") if g else ("high", f"{hi} → {m-1}")
    o.append(step(V, name="capacity", ptr={"L": IX(lo), "M": IX(m), "H": IX(hi)}, ok=[IX(m)] if g else None, hl=None if g else [IX(m)], dim=dim,
        vars={**({"ans": f"{ans} → {m}"} if g else {"ans": ans}), mv[0]: mv[1]}, changed=(["ans", mv[0]] if g else [mv[0]]),
        check=f"check({m}): " + txt(m) + (" ✅" if g else " ❌"),
        en=("Works → store, try " + ("smaller" if True else "bigger")) if g else ("Fails → go " + ("right (bigger)" if True else "left (smaller)")),
        hi=("Chalta hai → store, " + ("chhota" if True else "bada") + " try karo") if g else ("Fail → " + ("right (bada)" if True else "left (chhota)") + " jao"),
        title=f"low={lo}, high={hi}, mid={m}"))
    if g:
        ans = m
        if True: hi = m - 1
        else: lo = m + 1
    elif True: lo = m + 1
    else: hi = m - 1
o.append(step(V, name="capacity", ok=[IX(ans)], vars={"low": lo, "high": hi, "answer": ans}, final=True, en=f"low > high. Answer = {ans}.", hi=f"low > high. Answer = {ans}."))
b = []; prev = None
for x in V:
    g = ok(x)
    b.append(step(V, name="capacity", ptr={"x": IX(x)}, ok=[IX(x)] if g else None, hl=None if g else [IX(x)], check=f"check({x}): " + txt(x) + (" ✅" if g else " ❌"), en="Try values one by one.", hi="Values ek-ek karke try.", title=f"x = {x}"))
    if True and g: res = x; break
    if False and not g: res = prev; break
    prev = x
else:
    res = prev
b.append(step(V, name="capacity", ok=[IX(res)], vars={"answer": res}, final=True, en=f"Answer = {res}.", hi=f"Answer = {res}."))
for _s in o + b:
    for _a in _s.get('arrays', []): _a['noix'] = True

DRY = {"brute": {"input": "weights = [3, 2, 2, 4, 1, 4], days = 3", "steps": b}, "optimal": {"input": "weights = [3, 2, 2, 4, 1, 4], days = 3", "steps": o}}
