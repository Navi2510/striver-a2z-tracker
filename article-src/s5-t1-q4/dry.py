from dryhelp import mstep, step, arr
W = ["flower", "flow", "flight"]; L = max(map(len, W))
G = [list(w) + [" "] * (L - len(w)) for w in W]
o = []
for col in range(3):
    c = W[0][col]; bad = [r for r in range(3) if col >= len(W[r]) or W[r][col] != c]
    o.append(mstep(G, ok=[(r, col) for r in range(3) if r not in bad], hl=[(r, col) for r in bad], dim=[(r, x) for r in range(3) for x in range(col + 1, L)], vars={"col": col, "char": c}, check=(f"column {col}: all '{c}' ✅" if not bad else f"column {col}: '{W[bad[0]][col]}' != '{c}' → stop"), en="Compare one column.", hi="Ek column compare.", title=f"col = {col}"))
    if bad: break
o.append(mstep(G, ok=[(r, x) for r in range(3) for x in range(2)], vars={"answer": "fl"}, final=True, en="Prefix of length 2.", hi="Length 2 ka prefix."))
b = []; p = "flower"
for w in W[1:]:
    while not w.startswith(p):
        b.append(step(arrays=[arr(list(p), "prefix", hl=[len(p) - 1]), arr(list(w), "string")], check=f"\"{w}\" does not start with \"{p}\" → chop", en="Shrink the prefix.", hi="Prefix chhota.", title=f"vs {w}"))
        p = p[:-1]
    b.append(step(arrays=[arr(list(p), "prefix", ok=list(range(len(p)))), arr(list(w), "string", ok=list(range(len(p))))], check=f"\"{w}\" starts with \"{p}\" ✅", en="Move to the next string.", hi="Agli string.", title=f"vs {w}"))
b.append(step(arrays=[arr(list(p), "prefix", ok=[0, 1])], vars={"answer": p}, final=True, en="fl.", hi="fl."))
srt = sorted(W)
s2 = [step(arrays=[arr(list(srt[0]), "first"), arr(list(srt[1]), "middle"), arr(list(srt[2]), "last")], check="sorted: flight, flow, flower", en="Sort lexicographically.", hi="Lexicographic sort.", title="sort"),
      step(arrays=[arr(list(srt[0]), "first", ok=[0, 1], hl=[2]), arr(list(srt[2]), "last", ok=[0, 1], hl=[2])], check="f=f, l=l, i≠o → stop at 2", en="Compare only the extremes.", hi="Sirf extremes compare.", title="first vs last"),
      step(arrays=[arr(list("fl"), "answer", ok=[0, 1])], vars={"answer": "fl"}, final=True, en="fl.", hi="fl.")]
I = 'strs = ["flower", "flow", "flight"]'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}, "sorting": {"input": I, "steps": s2}}
