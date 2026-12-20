from dryhelp import step, arr
A = [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]
def sim(mode):
    out = []; l = 0; cnt = {}; best = 0
    for r, x in enumerate(A):
        cnt[x] = cnt.get(x, 0) + 1; m = ""
        def drop():
            nonlocal l
            cnt[A[l]] -= 1
            if cnt[A[l]] == 0: del cnt[A[l]]
            l += 1
        if mode == "while":
            while len(cnt) > 2: drop(); m = "shrink"
        elif len(cnt) > 2: drop(); m = "slide"
        if len(cnt) <= 2: best = max(best, r - l + 1)
        out.append(step(arrays=[arr(A, "fruits", ok=list(range(l, r + 1)), ptr={"l": l, "r": r} if l != r else {"l,r": l})], vars={"types": ",".join(map(str, cnt)), "best": best}, check=(m + "; " if m else "") + f"{len(cnt)} types", en="Two baskets.", hi="Do baskets.", title=f"r = {r}"))
    out.append(step(vars={"answer": best}, final=True, en="5 (1 2 1 1 2).", hi="5 (1 2 1 1 2)."))
    return out
b = [step(arrays=[arr(A, "fruits", ok=[3, 4, 5, 6, 7], hl=[8])], vars={"best": 5}, check="i = 3: 1 2 1 1 2 then 3 → break", en="Best start.", hi="Best start.", title="i = 3"), step(vars={"answer": 5}, final=True, en="5.", hi="5.")]
DRY = {"brute": {"input": "[3,3,3,1,2,1,1,2,3,3,4]", "steps": b}, "better": {"input": "[3,3,3,1,2,1,1,2,3,3,4]", "steps": sim("while")}, "optimal": {"input": "[3,3,3,1,2,1,1,2,3,3,4]", "steps": sim("if")}}
