from dryhelp import step, arr
S = [1, 3, 0, 5, 8, 5]; E = [2, 4, 6, 7, 9, 9]
idx = sorted(range(6), key=lambda i: E[i]); last = -1; c = 0; o = []
o.append(step(arrays=[arr([f"({S[i]},{E[i]})" for i in idx], "sorted by end")], en="Sort by end.", hi="End se sort.", title="sort"))
for i in idx:
    ok = S[i] > last
    if ok: c += 1; prev = last; last = E[i]
    o.append(step(vars={"meeting": f"({S[i]},{E[i]})", "lastEnd": last, "count": c}, check=(f"{S[i]} > {prev} → take" if ok else f"{S[i]} ≤ {last} → skip"), en="Take if it starts after lastEnd.", hi="lastEnd ke baad shuru ho to lo.", title=f"({S[i]},{E[i]})"))
o.append(step(vars={"answer": c}, final=True, en="4 meetings.", hi="4 meetings."))
b = [step(vars={"lastEnd": -1, "pick": "(1,2)"}, check="all are free → earliest end is (1,2)", en="Scan all.", hi="Sab scan.", title="round 1"),
     step(vars={"lastEnd": 2, "pick": "(3,4)"}, check="starts > 2: (3,4), (5,7), (8,9), (5,9) → earliest end (3,4)", en="Scan again.", hi="Phir scan.", title="round 2"),
     step(vars={"lastEnd": 4, "pick": "(5,7)"}, check="starts > 4: (5,7), (8,9), (5,9) → (5,7)", en="Scan again.", hi="Phir scan.", title="round 3"),
     step(vars={"lastEnd": 7, "pick": "(8,9)"}, check="starts > 7: (8,9)", en="Last one.", hi="Aakhri.", title="round 4"),
     step(vars={"answer": 4}, final=True, en="No meeting starts after 9.", hi="9 ke baad koi nahi.")]
DRY = {"brute": {"input": "start = [1, 3, 0, 5, 8, 5], end = [2, 4, 6, 7, 9, 9]", "steps": b}, "optimal": {"input": "start = [1, 3, 0, 5, 8, 5], end = [2, 4, 6, 7, 9, 9]", "steps": o}}
