from dryhelp import step, arr
A = [1, 0, 1, 0, 1]
def am(g, tag):
    out = []; l = 0; s = 0; c = 0
    for r, x in enumerate(A):
        s += x
        while s > g: s -= A[l]; l += 1
        c += r - l + 1
        out.append(step(arrays=[arr(A, "nums", ok=list(range(l, r + 1)), ptr={"l": l, "r": r} if l != r else {"l,r": l})], vars={"sum": s, "add": r - l + 1, tag: c}, changed=[tag], check=f"window sum {s} ≤ {g} → +{r - l + 1}", en="All subarrays ending at r inside the window.", hi="Window ke andar r pe khatam saare subarrays.", title=f"{tag} r={r}"))
    return out, c
s2, c2 = am(2, "atMost(2)"); s1, c1 = am(1, "atMost(1)")
o = s2 + s1 + [step(vars={"atMost(2)": c2, "atMost(1)": c1, "answer": c2 - c1}, final=True, check=f"{c2} − {c1}", en="Exactly 2.", hi="Exactly 2.")]
bt = []; seen = {0: 1}; p = 0; cnt = 0
for r, x in enumerate(A):
    p += x; add = seen.get(p - 2, 0); cnt += add; seen[p] = seen.get(p, 0) + 1
    bt.append(step(arrays=[arr(A, "nums", ptr={"r": r})], vars={"prefix": p, "need": p - 2, "add": add, "cnt": cnt, "map": " ".join(f"{k}:{v}" for k, v in seen.items())}, changed=["cnt"] if add else None, check=f"seen[{p - 2}] = {add}", en="Earlier prefixes that leave sum 2.", hi="Pichhle prefixes jo sum 2 chhodte.", title=f"r = {r}"))
bt.append(step(vars={"answer": cnt}, final=True, en="4.", hi="4."))
b = [step(arrays=[arr(A, "nums", ok=[0, 1, 2])], check="i=0: [1,0,1] and [1,0,1,0] → 2", en="Start 0.", hi="Start 0.", title="i = 0"), step(arrays=[arr(A, "nums", ok=[1, 2, 3, 4])], check="i=1: [0,1,0,1] → 1; i=2: [1,0,1] → 1", en="Starts 1, 2.", hi="Starts 1, 2.", title="i = 1, 2"), step(vars={"answer": 4}, final=True, en="4.", hi="4.")]
DRY = {"brute": {"input": "[1,0,1,0,1], goal = 2", "steps": b}, "better": {"input": "[1,0,1,0,1], goal = 2", "steps": bt}, "optimal": {"input": "[1,0,1,0,1], goal = 2", "steps": o}}
