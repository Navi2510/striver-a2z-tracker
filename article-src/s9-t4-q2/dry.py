from dryhelp import step, arr
P = [100, 80, 60, 70, 60, 75, 85]
o = []; st = []
for p in P:
    s = 1; m = []
    while st and st[-1][0] <= p: s += st[-1][1]; m.append(f"pop ({st[-1][0]},{st[-1][1]})"); st.pop()
    st.append((p, s))
    o.append(step(arrays=[arr([f"({a},{b})" for a, b in st], "stack (price,span)", ok=[len(st) - 1])], vars={"span": s}, check=("; ".join(m) + " → " if m else "") + f"span {s}", en="Absorb smaller days.", hi="Chhote din absorb.", title=f"next({p})"))
o.append(step(vars={"spans": "1, 1, 1, 2, 1, 4, 6"}, final=True, en="Each day pushed/popped once.", hi="Har din ek baar push/pop."))
DRY = {"brute": {"input": "100, 80, 60, 70, 60, 75, 85", "steps": o}, "optimal": {"input": "100, 80, 60, 70, 60, 75, 85", "steps": o}}
