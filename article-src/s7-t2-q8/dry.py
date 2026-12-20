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
