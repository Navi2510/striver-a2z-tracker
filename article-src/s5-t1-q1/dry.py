from dryhelp import step
S = list("(()())(())")
o = []; d = 0; ans = ""
for i, c in enumerate(S):
    if c == '(':
        keep = d > 0; d += 1
    else:
        d -= 1; keep = d > 0
    if keep: ans += c
    o.append(step(S, name="s", ptr={"i": i}, ok=[i] if keep else None, hl=None if keep else [i], vars={"depth": d, "ans": ans or '""'}, changed=["ans"] if keep else ["depth"], check=(f"'{c}' kept (inner)" if keep else f"'{c}' skipped (outermost)"), en=("Inner bracket: keep." if keep else "Outer bracket: drop."), hi=("Andar ka: rakho." if keep else "Bahar ka: hatao."), title=f"i = {i}"))
o.append(step(S, name="s", vars={"answer": ans}, final=True, en="()()().", hi="()()()."))
b = []; bal = 0; st = 0; ans = ""
for i, c in enumerate(S):
    bal += 1 if c == '(' else -1
    if bal == 0:
        ans += "".join(S[st + 1:i])
        b.append(step(S, name="s", ok=list(range(st + 1, i)), hl=[st, i], vars={"balance": 0, "ans": ans}, changed=["ans"], check=f"primitive s[{st}..{i}] → keep s[{st+1}..{i-1}]", en="Balance back to 0: one primitive done.", hi="Balance 0: ek primitive poora.", title=f"i = {i}"))
        st = i + 1
b.append(step(S, name="s", vars={"answer": ans}, final=True, en="()()().", hi="()()()."))
I = 's = "(()())(())"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
