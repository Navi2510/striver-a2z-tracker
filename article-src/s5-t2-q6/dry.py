from dryhelp import step
S = list("babad"); n = 5
o = []; bl, bn = 0, 0
for c in range(n):
    for (l, r, kind) in ((c, c, "odd"), (c, c + 1, "even")):
        l0, r0 = l, r
        while l >= 0 and r < n and S[l] == S[r]: l -= 1; r += 1
        ln = r - l - 1
        better = ln > bn
        if better: bn, bl = ln, l + 1
        if ln > 0 or kind == "odd":
            o.append(step(S, name="s", ptr={"l0": l0, "r0": min(r0, n - 1)} if kind == "even" else {"c": c}, ok=list(range(l + 1, r)) if ln else None, vars={"length": ln, "best": "".join(S[bl:bl + bn])}, changed=["best"] if better else None, check=f"{kind} centre {('(' + str(l0) + ',' + str(r0) + ')') if kind == 'even' else c}: palindrome s[{l+1}..{r-1}] = \"{''.join(S[l+1:r])}\"", en="Expand while the ends match.", hi="Ends match hone tak expand.", title=f"{kind} @ {c}"))
o.append(step(S, name="s", ok=list(range(bl, bl + bn)), vars={"answer": "".join(S[bl:bl + bn])}, final=True, en="bab (aba is equally long).", hi="bab (aba bhi utna hi lamba)."))
b = []
for (i, j) in ((0, 1), (0, 2), (0, 3), (0, 4), (1, 3), (1, 4), (2, 4)):
    sub = S[i:j + 1]; p = sub == sub[::-1]
    b.append(step(S, name="s", ok=list(range(i, j + 1)) if p else None, hl=list(range(i, j + 1)) if not p else None, check=f"\"{''.join(sub)}\" " + ("palindrome ✅" if p else "no"), en="Two-pointer check.", hi="Two-pointer check.", title=f"i={i}, j={j}"))
b.append(step(S, name="s", ok=[0, 1, 2], vars={"answer": "bab"}, final=True, en="Longest = 3.", hi="Sabse lamba = 3."))
I = 's = "babad"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
