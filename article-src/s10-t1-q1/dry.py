from dryhelp import step, arr
S = list("cadbzabcd")
o = []; last = {}; l = 0; best = 0
for r, c in enumerate(S):
    msg = ""
    if last.get(c, -1) >= l: msg = f"'{c}' seen at {last[c]} ≥ l → l = {last[c] + 1}; "; l = last[c] + 1
    last[c] = r; best = max(best, r - l + 1)
    o.append(step(arrays=[arr(S, "s", ok=list(range(l, r + 1)), ptr={"l": l, "r": r} if l != r else {"l,r": l})], vars={"len": r - l + 1, "best": best}, changed=["best"] if r - l + 1 == best else None, check=msg + f"last['{c}'] = {r}", en="Window has no repeats.", hi="Window me repeat nahi.", title=f"r = {r}"))
o.append(step(vars={"answer": best}, final=True, en="Longest = 5 (cadbz).", hi="Sabse lambi = 5 (cadbz)."))
bt = []; cnt = {}; l = 0; best = 0
for r, c in enumerate(S):
    cnt[c] = cnt.get(c, 0) + 1; rem = []
    while cnt[c] > 1: cnt[S[l]] -= 1; rem.append(S[l]); l += 1
    best = max(best, r - l + 1)
    if rem or r in (0, 4):
        bt.append(step(arrays=[arr(S, "s", ok=list(range(l, r + 1)), ptr={"l": l, "r": r})], vars={"best": best}, check=(f"cnt['{c}'] = 2 → remove {rem}" if rem else f"add '{c}'"), en="Shrink while repeated.", hi="Repeat ho tab tak shrink.", title=f"r = {r}"))
bt.append(step(vars={"answer": best}, final=True, en="5.", hi="5."))
b = [step(arrays=[arr(S, "s", ok=[0, 1, 2, 3, 4], hl=[5])], vars={"best": 5}, check="i = 0: c a d b z then 'a' repeats → break", en="Start 0.", hi="Start 0.", title="i = 0"),
     step(arrays=[arr(S, "s", ok=[1, 2, 3, 4], hl=[5])], vars={"best": 5}, check="i = 1: a d b z then 'a' → break", en="Start 1.", hi="Start 1.", title="i = 1"),
     step(vars={"answer": 5}, final=True, en="Every start tried.", hi="Har start try.")]
DRY = {"brute": {"input": 's = "cadbzabcd"', "steps": b}, "better": {"input": 's = "cadbzabcd"', "steps": bt}, "optimal": {"input": 's = "cadbzabcd"', "steps": o}}
