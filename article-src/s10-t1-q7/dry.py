from dryhelp import step, arr
S = list("abcabc")
o = []; last = {"a": -1, "b": -1, "c": -1}; cnt = 0
for r, c in enumerate(S):
    last[c] = r; m = min(last.values()); cnt += m + 1
    o.append(step(arrays=[arr(S, "s", ok=list(range(0, m + 1)) if m >= 0 else None, ptr={"r": r})], vars={"last": f"a{last['a']} b{last['b']} c{last['c']}", "add": m + 1, "cnt": cnt}, changed=["cnt"] if m >= 0 else None, check=f"min(last) = {m} → +{m + 1}", en="Green = valid starts.", hi="Green = valid starts.", title=f"r = {r}"))
o.append(step(vars={"answer": cnt}, final=True, en="10.", hi="10."))
b = [step(arrays=[arr(S, "s", ok=[0, 1, 2])], check="i = 0: complete at j = 2 → add 6 − 2 = 4", en="Start 0.", hi="Start 0.", title="i = 0"), step(check="i = 1: j = 3 → 3; i = 2: j = 4 → 2; i = 3: j = 5 → 1", en="Other starts.", hi="Baaki starts.", title="i = 1..3"), step(vars={"answer": 10}, final=True, en="4 + 3 + 2 + 1 = 10.", hi="4 + 3 + 2 + 1 = 10.")]
DRY = {"brute": {"input": 's = "abcabc"', "steps": b}, "optimal": {"input": 's = "abcabc"', "steps": o}}
