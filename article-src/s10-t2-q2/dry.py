from dryhelp import step, arr
A = [1, 2, 1, 2, 3]
def am(k, tag):
    out = []; l = 0; f = {}; c = 0
    for r, x in enumerate(A):
        f[x] = f.get(x, 0) + 1
        while len(f) > k:
            f[A[l]] -= 1
            if f[A[l]] == 0: del f[A[l]]
            l += 1
        c += r - l + 1
        out.append(step(arrays=[arr(A, "nums", ok=list(range(l, r + 1)), ptr={"l": l, "r": r} if l != r else {"l,r": l})], vars={"distinct": len(f), "add": r - l + 1, tag: c}, changed=[tag], check=f"+{r - l + 1}", en="Count windows ending at r.", hi="r pe khatam windows count.", title=f"{tag} r={r}"))
    return out, c
s2, c2 = am(2, "atMost(2)"); s1, c1 = am(1, "atMost(1)")
o = s2 + s1 + [step(vars={"answer": c2 - c1}, final=True, check=f"{c2} − {c1}", en="Exactly 2 distinct.", hi="Exactly 2 distinct.")]
b = [step(arrays=[arr(A, "nums", ok=[0, 1, 2, 3], hl=[4])], check="i = 0: [1,2] [1,2,1] [1,2,1,2] → 3; then 3 → break", en="Start 0.", hi="Start 0.", title="i = 0"), step(check="i = 1: 2; i = 2: 1; i = 3: 1 → total 7", en="Other starts.", hi="Baaki starts.", title="i = 1..3"), step(vars={"answer": 7}, final=True, en="7.", hi="7.")]
DRY = {"brute": {"input": "[1,2,1,2,3], k = 2", "steps": b}, "optimal": {"input": "[1,2,1,2,3], k = 2", "steps": o}}
