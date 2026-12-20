from dryhelp import step, arr
S = list("AABABBA"); K = 1
o = []; cnt = {}; l = 0; mf = 0; best = 0
for r, c in enumerate(S):
    cnt[c] = cnt.get(c, 0) + 1; mf = max(mf, cnt[c]); m = ""
    if (r - l + 1) - mf > K: cnt[S[l]] -= 1; m = f"invalid → drop '{S[l]}'; "; l += 1
    best = max(best, r - l + 1)
    o.append(step(arrays=[arr(S, "s", ok=list(range(l, r + 1)), ptr={"l": l, "r": r} if l != r else {"l,r": l})], vars={"maxf": mf, "changes": (r - l + 1) - mf, "best": best}, check=m + f"len {r - l + 1} − maxf {mf}", en="Changes = length − maxFreq.", hi="Changes = length − maxFreq.", title=f"r = {r}"))
o.append(step(vars={"answer": best}, final=True, en="4.", hi="4."))
DRY = {"brute": {"input": 's = "AABABBA", k = 1', "steps": o}, "better": {"input": 's = "AABABBA", k = 1', "steps": o}, "optimal": {"input": 's = "AABABBA", k = 1', "steps": o}}
