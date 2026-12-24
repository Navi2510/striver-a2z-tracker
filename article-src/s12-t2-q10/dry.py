from dryhelp import step, arr
IV = sorted([[1, 3], [2, 6], [8, 10], [15, 18]]); res = []; o = [step(arrays=[arr([f"[{a},{b}]" for a, b in IV], "sorted")], en="Sort by start.", hi="Start se sort.", title="sort")]
for a, b in IV:
    if not res or res[-1][1] < a: res.append([a, b]); m = f"[{a},{b}] starts after last end → new"
    else: res[-1][1] = max(res[-1][1], b); m = f"[{a},{b}] overlaps → extend to {res[-1][1]}"
    o.append(step(arrays=[arr([f"[{x},{y}]" for x, y in res], "res", hl=[len(res) - 1])], check=m, en="Compare with the last.", hi="Last se compare.", title=f"[{a},{b}]"))
o.append(step(vars={"answer": "[[1,6],[8,10],[15,18]]"}, final=True, en="Done.", hi="Done."))
b = [step(arrays=[arr(["[1,3]", "[2,6]", "[8,10]", "[15,18]"], "sorted", hl=[0, 1])], vars={"s": 1, "e": 6}, check="i = 0: scan j = 1 (2 ≤ 3 → e 6), j = 2 (8 > 6 stop)", en="Grow by scanning.", hi="Scan se badhao.", title="i = 0"),
     step(arrays=[arr(["[1,3]", "[2,6]", "[8,10]", "[15,18]"], "sorted", hl=[1])], check="i = 1: 6 ≤ 6 inside [1,6] → skip", en="Skip.", hi="Skip.", title="i = 1"),
     step(arrays=[arr(["[1,3]", "[2,6]", "[8,10]", "[15,18]"], "sorted", ok=[2, 3])], check="i = 2, 3: new intervals", en="No overlaps.", hi="Overlap nahi.", title="i = 2, 3"),
     step(vars={"answer": "[[1,6],[8,10],[15,18]]"}, final=True, en="Same.", hi="Same.")]
DRY = {"brute": {"input": "intervals = [[1,3],[2,6],[8,10],[15,18]]", "steps": b}, "optimal": {"input": "intervals = [[1,3],[2,6],[8,10],[15,18]]", "steps": o}}
