from dryhelp import step, arr
g = [1, 3, 5]; s = [1, 2, 4, 6]
b = [step(arrays=[arr(g, "g", hl=[0]), arr(s, "s", ok=[0])], check="greed 1 → smallest fit 1", en="Use cookie 1.", hi="Cookie 1.", title="child 1"),
     step(arrays=[arr(g, "g", hl=[1]), arr(s, "s", ok=[2], dim=[0])], check="greed 3 → smallest fit 4", en="Skip 2 (too small).", hi="2 chhota.", title="child 3"),
     step(arrays=[arr(g, "g", hl=[2]), arr(s, "s", ok=[3], dim=[0, 2])], check="greed 5 → 6", en="Last cookie fits.", hi="Last cookie fit.", title="child 5"),
     step(vars={"answer": 3}, final=True, en="3 happy.", hi="3 khush.")]
o = []; l = r = 0
while l < len(s) and r < len(g):
    hit = s[l] >= g[r]
    o.append(step(arrays=[arr(g, "g", ptr={"r": r}), arr(s, "s", ptr={"l": l})], vars={"happy": r + hit}, check=f"s[{l}] = {s[l]} {'≥' if hit else '<'} g[{r}] = {g[r]} → " + ("child happy, r++" if hit else "too small, skip"), en="Move l every time.", hi="l hamesha aage.", title=f"l = {l}"))
    if hit: r += 1
    l += 1
o.append(step(vars={"answer": r}, final=True, en="r = 3.", hi="r = 3."))
DRY = {"brute": {"input": "g = [1, 3, 5], s = [1, 2, 4, 6]", "steps": b}, "optimal": {"input": "g = [1, 3, 5], s = [1, 2, 4, 6]", "steps": o}}
