from dryhelp import step, arr
S = list("ADOBECODEBANC"); T = "ABC"
o = []; need = {c: 0 for c in set(S) | set(T)}
for c in T: need[c] += 1
miss = len(T); l = 0; best = None
for r, c in enumerate(S):
    if need[c] > 0: miss -= 1
    need[c] -= 1
    recs = []
    while miss == 0:
        if best is None or r - l + 1 < best[1] - best[0] + 1: best = (l, r); recs.append("".join(S[l:r + 1]))
        need[S[l]] += 1
        if need[S[l]] > 0: miss += 1
        l += 1
    if recs or r in (0, 5):
        o.append(step(arrays=[arr(S, "s", ok=list(range(best[0], best[1] + 1)) if best else None, ptr={"l": l, "r": r})], vars={"missing": miss, "best": "".join(S[best[0]:best[1] + 1]) if best else "—"}, changed=["best"] if recs else None, check=(f"valid → recorded {recs}, shrunk until a needed char left" if recs else f"add '{c}'"), en="Green = best so far.", hi="Green = ab tak ka best.", title=f"r = {r}"))
o.append(step(vars={"answer": "BANC"}, final=True, en='"BANC".', hi='"BANC".'))
b = [step(arrays=[arr(S, "s", ok=list(range(0, 6)))], check="i = 0: first cover at j = 5 → ADOBEC (6)", en="Start 0.", hi="Start 0.", title="i = 0"), step(arrays=[arr(S, "s", ok=list(range(9, 13)))], check="i = 9: BANC (4) — shortest", en="Start 9.", hi="Start 9.", title="i = 9"), step(vars={"answer": "BANC"}, final=True, en="Checked every start.", hi="Har start check.")]
DRY = {"brute": {"input": 's = "ADOBECODEBANC", t = "ABC"', "steps": b}, "optimal": {"input": 's = "ADOBECODEBANC", t = "ABC"', "steps": o}}
