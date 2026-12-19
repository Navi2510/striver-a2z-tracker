from dryhelp import step
S = sorted([0, 3, 4, 7, 10, 9]); K = 4
def place(d):
    c, last, at = 1, S[0], [S[0]]
    for s in S[1:]:
        if s - last >= d: c += 1; last = s; at.append(s)
    return at
LO, HI = 1, 10
V = list(range(LO, HI + 1))
def ok(x): return len(place(x)) >= K
def txt(x): return f"cows at " + " → ".join(map(str, place(x))) + f" = {len(place(x))} >= 4"
def IX(i): return i - LO
o = []; lo, hi, ans = LO, HI, -1
while lo <= hi:
    m = lo + (hi - lo) // 2; dim = [IX(i) for i in V if i < lo or i > hi]; g = ok(m)
    if False:
        mv = ("high", f"{hi} → {m-1}") if g else ("low", f"{lo} → {m+1}")
    else:
        mv = ("low", f"{lo} → {m+1}") if g else ("high", f"{hi} → {m-1}")
    o.append(step(V, name="distance d", ptr={"L": IX(lo), "M": IX(m), "H": IX(hi)}, ok=[IX(m)] if g else None, hl=None if g else [IX(m)], dim=dim,
        vars={**({"ans": f"{ans} → {m}"} if g else {"ans": ans}), mv[0]: mv[1]}, changed=(["ans", mv[0]] if g else [mv[0]]),
        check=f"check({m}): " + txt(m) + (" ✅" if g else " ❌"),
        en=("Works → store, try " + ("smaller" if False else "bigger")) if g else ("Fails → go " + ("right (bigger)" if False else "left (smaller)")),
        hi=("Chalta hai → store, " + ("chhota" if False else "bada") + " try karo") if g else ("Fail → " + ("right (bada)" if False else "left (chhota)") + " jao"),
        title=f"low={lo}, high={hi}, mid={m}"))
    if g:
        ans = m
        if False: hi = m - 1
        else: lo = m + 1
    elif False: lo = m + 1
    else: hi = m - 1
o.append(step(V, name="distance d", ok=[IX(ans)], vars={"low": lo, "high": hi, "answer": ans}, final=True, en=f"low > high. Answer = {ans}.", hi=f"low > high. Answer = {ans}."))
b = []; prev = None
for x in V:
    g = ok(x)
    b.append(step(V, name="distance d", ptr={"x": IX(x)}, ok=[IX(x)] if g else None, hl=None if g else [IX(x)], check=f"check({x}): " + txt(x) + (" ✅" if g else " ❌"), en="Try values one by one.", hi="Values ek-ek karke try.", title=f"x = {x}"))
    if False and g: res = x; break
    if True and not g: res = prev; break
    prev = x
else:
    res = prev
b.append(step(V, name="distance d", ok=[IX(res)], vars={"answer": res}, final=True, en=f"Answer = {res}.", hi=f"Answer = {res}."))
for _s in o + b:
    for _a in _s.get('arrays', []): _a['noix'] = True

DRY = {"brute": {"input": "stalls = [0, 3, 4, 7, 10, 9], k = 4", "steps": b}, "optimal": {"input": "stalls = [0, 3, 4, 7, 10, 9], k = 4", "steps": o}}
