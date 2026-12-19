from dryhelp import step
S = list("aabcb"); o = []; total = 0
for i in range(2):
    f = {}
    for j in range(i, 5):
        f[S[j]] = f.get(S[j], 0) + 1; mx, mn = max(f.values()), min(f.values()); total += mx - mn
        o.append(step(S, name="s", ptr={"i": i, "j": j}, ok=list(range(i, j + 1)), vars={"counts": " ".join(f"{k}:{v}" for k, v in sorted(f.items())), "beauty": f"{mx} - {mn} = {mx - mn}", "sum": total}, changed=["sum"] if mx != mn else None, check=f"add '{S[j]}' → one count changes", en="Extend by one character.", hi="Ek character badhao.", title=f"s[{i}..{j}]"))
o.append(step(S, name="s", vars={"sum after i = 0, 1": total, "answer": 5}, final=True, en="Starts 2, 3, 4 add 1 more (\"bcb\") → 5.", hi="Starts 2, 3, 4 se 1 aur (\"bcb\") → 5."))
b = []
for (i, j) in ((0, 2), (0, 4), (2, 4)):
    sub = S[i:j + 1]; f = {c: sub.count(c) for c in set(sub)}
    b.append(step(S, name="s", ok=list(range(i, j + 1)), vars={"counts": " ".join(f"{k}:{v}" for k, v in sorted(f.items())), "beauty": max(f.values()) - min(f.values())}, check=f"recount \"{''.join(sub)}\" from scratch ({len(sub)} steps)", en="Brute recounts every substring.", hi="Brute har substring dobara ginta.", title=f"s[{i}..{j}]"))
b.append(step(S, name="s", vars={"answer": 5}, final=True, en="Same answer, more work.", hi="Wahi answer, zyada kaam."))
I = 's = "aabcb"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
