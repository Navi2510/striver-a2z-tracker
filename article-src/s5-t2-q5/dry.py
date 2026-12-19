from dryhelp import step, arr
S = list("pqpqs")
def am(k, tag):
    st = []; f = {}; left = 0; cnt = 0
    for r in range(5):
        f[S[r]] = f.get(S[r], 0) + 1
        while len([x for x in f.values() if x]) > k:
            f[S[left]] -= 1; left += 1
        cnt += r - left + 1
        st.append(step(S, name="s", ptr={"L": left, "R": r}, ok=list(range(left, r + 1)), dim=list(range(left)), vars={"distinct": len([x for x in f.values() if x]), "+": r - left + 1, f"atMost({k})": cnt}, changed=[f"atMost({k})"], check=f"window s[{left}..{r}] → add {r} - {left} + 1 = {r - left + 1}", en="Count substrings ending at R.", hi="R pe khatam substrings gino.", title=f"{tag} R = {r}"))
    return st, cnt
a, A2 = am(2, "atMost(2)"); b1, A1 = am(1, "atMost(1)")
o = a + b1 + [step(S, name="s", vars={"atMost(2)": A2, "atMost(1)": A1, "answer": f"{A2} - {A1} = {A2 - A1}"}, final=True, en="Exactly 2 distinct: 7 substrings.", hi="Exactly 2 distinct: 7 substrings.")]
b = []; cnt = 0
for i in range(2):
    seen = set()
    for j in range(i, 5):
        seen.add(S[j]); d = len(seen)
        if d == 2: cnt += 1
        b.append(step(S, name="s", ptr={"i": i, "j": j}, ok=list(range(i, j + 1)) if d == 2 else None, hl=list(range(i, j + 1)) if d != 2 else None, vars={"distinct": d, "count": cnt}, check=("distinct = 2 ✅ count++" if d == 2 else ("distinct > 2 → break" if d > 2 else "distinct = 1")), en="Extend j.", hi="j badhao.", title=f"i={i}, j={j}"))
        if d > 2: break
b.append(step(S, name="s", vars={"count so far (i ≤ 1)": cnt, "answer": 7}, final=True, en="Continuing for i = 2, 3, 4 adds the rest → 7.", hi="i = 2, 3, 4 ke liye baaki jud ke → 7."))
I = 's = "pqpqs", k = 2'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
