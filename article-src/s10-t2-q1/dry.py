from dryhelp import step, arr
S = list("aaabbccd"); K = 2
def sim(mode):
    out = []; l = 0; cnt = {}; best = 0
    for r, c in enumerate(S):
        cnt[c] = cnt.get(c, 0) + 1; m = ""
        def drop():
            nonlocal l
            cnt[S[l]] -= 1
            if cnt[S[l]] == 0: del cnt[S[l]]
            l += 1
        if mode == "while":
            while len(cnt) > K: drop(); m = "shrink"
        elif len(cnt) > K: drop(); m = "slide"
        if len(cnt) <= K: best = max(best, r - l + 1)
        out.append(step(arrays=[arr(S, "s", ok=list(range(l, r + 1)), ptr={"l": l, "r": r} if l != r else {"l,r": l})], vars={"distinct": len(cnt), "best": best}, check=(m + "; " if m else "") + f"{len(cnt)} distinct", en="Keep ≤ k distinct.", hi="≤ k distinct rakho.", title=f"r = {r}"))
    out.append(step(vars={"answer": best}, final=True, en="5.", hi="5."))
    return out
b = [step(arrays=[arr(S, "s", ok=[0, 1, 2, 3, 4], hl=[5])], vars={"best": 5}, check="i = 0: a a a b b then c → 3 distinct → break", en="Best start.", hi="Best start.", title="i = 0"), step(vars={"answer": 5}, final=True, en="5.", hi="5.")]
DRY = {"brute": {"input": 's = "aaabbccd", k = 2', "steps": b}, "better": {"input": 's = "aaabbccd", k = 2', "steps": sim("while")}, "optimal": {"input": 's = "aaabbccd", k = 2', "steps": sim("if")}}
