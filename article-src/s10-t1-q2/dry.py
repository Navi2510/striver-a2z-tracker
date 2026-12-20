from dryhelp import step, arr
A = [1, 1, 0, 0, 1, 1, 1, 0, 1]; K = 2
def sim(mode):
    out = []; l = 0; z = 0; best = 0
    for r, x in enumerate(A):
        z += x == 0; m = ""
        if mode == "while":
            while z > K: z -= A[l] == 0; l += 1; m = "shrink"
        elif z > K: z -= A[l] == 0; l += 1; m = "slide l by 1"
        if z <= K: best = max(best, r - l + 1)
        out.append(step(arrays=[arr(A, "nums", ok=[i for i in range(l, r + 1) if A[i] == 1], hl=[i for i in range(l, r + 1) if A[i] == 0], ptr={"l": l, "r": r} if l != r else {"l,r": l})], vars={"zeros": z, "best": best}, changed=["best"] if z <= K and r - l + 1 == best else None, check=(m + "; " if m else "") + f"window {r - l + 1}", en="Zeros highlighted.", hi="Zeros highlight.", title=f"r = {r}"))
    out.append(step(vars={"answer": best}, final=True, en="7 (indices 0..6).", hi="7 (index 0..6)."))
    return out
b = [step(arrays=[arr(A, "nums", ok=[0, 1, 4, 5, 6], hl=[2, 3, 7])], vars={"best": 7}, check="i = 0: zeros > 2 at j = 7 → break; length 7", en="Start 0.", hi="Start 0.", title="i = 0"), step(vars={"answer": 7}, final=True, en="Other starts are no better.", hi="Baaki starts behtar nahi.")]
DRY = {"brute": {"input": "[1,1,0,0,1,1,1,0,1], k = 2", "steps": b}, "better": {"input": "[1,1,0,0,1,1,1,0,1], k = 2", "steps": sim("while")}, "optimal": {"input": "[1,1,0,0,1,1,1,0,1], k = 2", "steps": sim("if")}}
