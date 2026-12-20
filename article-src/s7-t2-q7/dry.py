from dryhelp import rec
C = [2, 3]; T = 5
o = []; out = []
def go(i, t, cur, st):
    if t == 0:
        out.append(str(cur).replace(" ", "")); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], vars={"target": 0}, check=f"target 0 → save {cur}", en="Found one.", hi="Ek mila.", title=str(cur).replace(" ", ""))); return
    if i == len(C):
        o.append(rec(st, out=list(out) or None, outname="ans", vars={"target": t}, check="no candidates left", en="Dead end.", hi="Dead end.", title="end")); return
    if C[i] <= t: go(i, t - C[i], cur + [C[i]], st + [f"pick {C[i]}"])
    else: o.append(rec(st, out=list(out) or None, outname="ans", vars={"target": t}, check=f"{C[i]} > {t} → can't pick", en="Too big.", hi="Bahut bada.", title=f"{C[i]} ✂"))
    go(i + 1, t, cur, st + [f"skip {C[i]}"])
go(0, T, [], [])
o.append(rec([], out=out, outname="ans", final=True, en="Only [2, 3] makes 5.", hi="Sirf [2, 3] se 5."))
DRY = {"optimal": {"input": "candidates = [2, 3], target = 5", "steps": o}}
