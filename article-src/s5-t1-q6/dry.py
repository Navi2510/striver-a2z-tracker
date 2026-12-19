from dryhelp import step, arr
S, G = "abcde", "cdeab"; SS = S + S
o = [step(arrays=[arr(list(SS), "s + s")], vars={"len(s)": 5, "len(goal)": 5}, check="lengths equal ✅", en="Double the string.", hi="String double karo.", title="build s + s")]
for k in range(3):
    w = SS[k:k + 5]; hit = w == G
    o.append(step(arrays=[arr(list(SS), "s + s", ok=list(range(k, k + 5)) if hit else None, hl=None if hit else list(range(k, k + 5))), arr(list(G), "goal")], check=f"window at {k} = \"{w}\"" + (" == goal ✅" if hit else ""), en="Substring search (shown window by window).", hi="Substring search (window dar window).", title=f"k = {k}"))
o.append(step(arrays=[arr(list(SS), "s + s", ok=list(range(2, 7)))], vars={"answer": "true"}, final=True, en="Found at index 2.", hi="Index 2 pe mila."))
b = []
for k in range(3):
    r = S[k:] + S[:k]; hit = r == G
    b.append(step(arrays=[arr(list(r), f"rotation {k}", ok=list(range(5)) if hit else None), arr(list(G), "goal")], check=f"\"{r}\"" + (" == goal ✅" if hit else " != goal"), en="Build and compare.", hi="Banao aur compare.", title=f"k = {k}"))
b.append(step(arrays=[arr(list(G), "goal", ok=list(range(5)))], vars={"answer": "true"}, final=True, en="2 shifts.", hi="2 shifts."))
I = 's = "abcde", goal = "cdeab"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
