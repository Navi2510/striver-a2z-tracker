from dryhelp import step, arr
H = [2, 1, 5, 6, 2, 3]
bt = [step(arrays=[arr(H, "heights"), arr([-1, -1, 1, 2, 1, 4], "pse"), arr([1, 6, 4, 4, 6, 6], "nse"), arr([2, 6, 10, 6, 8, 3], "area", ok=[2])], vars={"best": 10}, final=True, check="h · (nse − pse − 1)", en="Max area 10.", hi="Max area 10.")]
o = []; st = []; best = 0
for i in range(7):
    h = 0 if i == 6 else H[i]; msgs = []
    while st and H[st[-1]] >= h:
        t = st.pop(); left = st[-1] if st else -1; area = H[t] * (i - left - 1); best = max(best, area); msgs.append(f"pop {H[t]}: {H[t]}×{i - left - 1}={area}")
    st.append(i)
    o.append(step(arrays=[arr(H + [0], "heights (+sentinel)", ptr={"i": i}), arr([H[x] if x < 6 else 0 for x in st], "stack (heights)")], vars={"best": best}, changed=["best"] if msgs else None, check="; ".join(msgs) if msgs else f"push {h}", en="Pop completes rectangles.", hi="Pop rectangles complete karta.", title=f"i = {i}"))
o.append(step(vars={"answer": best}, final=True, en="10.", hi="10."))
b = [step(arrays=[arr(H, "heights", ok=[2, 3])], vars={"min": 5, "width": 2, "area": 10}, check="range 2..3", en="Best range found by trying all.", hi="Sab try karke best range.", title="best range"),
     step(vars={"answer": 10}, final=True, en="10.", hi="10.")]
DRY = {"brute": {"input": "[2, 1, 5, 6, 2, 3]", "steps": b}, "better": {"input": "[2, 1, 5, 6, 2, 3]", "steps": bt}, "optimal": {"input": "[2, 1, 5, 6, 2, 3]", "steps": o}}
