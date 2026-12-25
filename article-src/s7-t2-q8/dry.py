from dryhelp import rec, arr
C = [1, 1, 2]; T = 3
b = [rec(["pick 1(a)", "pick 1(b)"], extra=[arr(C, "sorted", ok=[0, 1])], vars={"target": 1}, check="2 > 1 → stop", en="Branch with both 1s.", hi="Dono 1 wali branch.", title="1,1"),
     rec(["pick 1(a)", "skip 1(b)", "pick 2"], extra=[arr(C, "sorted", ok=[0, 2])], out=["[1,2]"], outname="set", check="target 0 → set.add([1,2])", en="First [1, 2].", hi="Pehla [1, 2].", title="1a,2"),
     rec(["skip 1(a)", "pick 1(b)", "pick 2"], extra=[arr(C, "sorted", ok=[1, 2])], out=["[1,2]"], outname="set", check="[1,2] again → set ignores it", en="Duplicate generated, then dropped.", hi="Duplicate bana, phir drop.", title="1b,2"),
     rec([], out=["[1,2]"], outname="set", final=True, en="Correct, but wasted work on the duplicate branch.", hi="Sahi, par duplicate branch pe kaam waste.")]
o = []; out = []
def go(start, t, cur, st):
    if t == 0:
        out.append(str(cur).replace(" ", "")); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], check=f"target 0 → {cur}", en="Record.", hi="Record.", title=str(cur).replace(" ", ""))); return
    for i in range(start, len(C)):
        if i > start and C[i] == C[i - 1]:
            o.append(rec(st or ["root"], extra=[arr(C, "sorted", hl=[i])], out=list(out) or None, outname="ans", check=f"i={i}: same value 1 at this position → skip", en="Skip the duplicate choice.", hi="Duplicate choice skip.", title="skip dup")); continue
        if C[i] > t:
            o.append(rec(st or ["root"], extra=[arr(C, "sorted", hl=[i])], out=list(out) or None, outname="ans", check=f"{C[i]} > {t} → break", en="Sorted: stop.", hi="Sorted: stop.", title="break")); break
        go(i + 1, t - C[i], cur + [C[i]], st + [f"take c[{i}]={C[i]}"])
go(0, T, [], [])
o.append(rec([], out=out, outname="ans", final=True, en="[1, 2] only once — the duplicate branch was never entered.", hi="[1, 2] sirf ek baar — duplicate branch me gaye hi nahi."))
DRY = {"brute": {"input": "candidates = [1, 1, 2], target = 3", "steps": b}, "optimal": {"input": "candidates = [1, 1, 2], target = 3", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

c = [1, 1, 2]; seen = []
t = RT("brute pick / not pick on sorted [1,1,2]; set removes duplicates")
def go(i, tg, cur, edge):
    t.call(f"{i},{tg}", edge=edge, lab=S(cur))
    if tg == 0:
        dup = S(cur) in seen
        if not dup: seen.append(S(cur))
        t.snap(f"target 0 → {S(cur)}" + (" already in set (duplicate!)" if dup else " → add to set"), en="Duplicates are generated, then filtered.", hi="Duplicates bante, phir filter.", title=S(cur), arrays=[lst(seen, "set")], vars={"i": i, "target": tg})
        t.ret("dup" if dup else "✓"); return
    if i == len(c) or c[i] > tg:
        t.snap(f"i = {i}: " + ("end" if i == len(c) else f"c[{i}] = {c[i]} > {tg}") + " → return", en="Dead end.", hi="Dead end.", title="✗", arrays=[lst(seen, "set")], vars={"i": i, "target": tg})
        t.ret("✗"); return
    go(i + 1, tg - c[i], cur + [c[i]], f"+{c[i]}")
    go(i + 1, tg, cur, "✗")
    t.ret()
go(0, 3, [], None)
t.snap("[1,2] was built twice — the set hid it", en="Answer [[1,1],[1,2]].", hi="Answer [[1,1],[1,2]].", final=True, arrays=[lst(seen, "set")], cur=None)
DRY["brute"] = {"input": "candidates = [1, 1, 2], target = 3", "steps": t.steps()}
ans = []
t = RT("loop version: node = target left; label = cur; same value skipped at the same level")
def go2(start, tg, cur, edge):
    t.call(f"t{tg}", edge=edge, lab=S(cur))
    if tg == 0:
        ans.append(S(cur))
        t.snap(f"target 0 → save {S(cur)}", en="Save.", hi="Save.", title=f"save {S(cur)}", arrays=[lst(c, "c", ptr={"start": start} if start < len(c) else None), lst(ans, "ans", ok=[len(ans) - 1])], vars={"start": start, "target": tg})
        t.ret("✓"); return
    for i in range(start, len(c)):
        if i > start and c[i] == c[i - 1]:
            t.snap(f"i = {i}: c[{i}] = c[{i - 1}] = {c[i]} at the same level → skip (would repeat)", en="Duplicate skip.", hi="Duplicate skip.", title=f"skip i={i}", arrays=[lst(c, "c", ptr={"start": start, "i": i}, hl=[i]), lst(ans, "ans")], vars={"start": start, "target": tg})
            continue
        if c[i] > tg:
            t.snap(f"i = {i}: c[{i}] = {c[i]} > {tg} → break (sorted)", en="Prune the rest.", hi="Baaki prune.", title="break", arrays=[lst(c, "c", ptr={"start": start, "i": i}, hl=[i]), lst(ans, "ans")], vars={"start": start, "target": tg})
            break
        t.snap(f"i = {i}: pick {c[i]} → call start = {i + 1}, target = {tg - c[i]}", en="Pick c[i] as the next element.", hi="c[i] agla element.", title=f"pick {c[i]}", arrays=[lst(c, "c", ptr={"start": start, "i": i}, hl=[i]), lst(ans, "ans")], vars={"start": start, "target": tg})
        go2(i + 1, tg - c[i], cur + [c[i]], f"+{c[i]}")
    t.ret()
go2(0, 3, [], None)
t.snap("no duplicates were ever built", en="[[1,1],[1,2]].", hi="[[1,1],[1,2]].", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": "candidates = [1, 1, 2], target = 3", "steps": t.steps()}
