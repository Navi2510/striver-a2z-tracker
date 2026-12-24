from dryhelp import step, arr
IV = [[1, 2], [2, 3], [3, 4], [1, 3]]
a = sorted(IV, key=lambda x: x[1]); keep = 1; le = a[0][1]
o = [step(arrays=[arr([f"[{x},{y}]" for x, y in a], "sorted by end", ok=[0])], vars={"keep": 1, "lastEnd": le}, en="Keep the first.", hi="Pehla rakho.", title="sort")]
for i in range(1, 4):
    s, e = a[i]
    if s >= le: keep += 1; le = e; m = f"{s} ≥ last end → keep"
    else: m = f"{s} < {le} → remove"
    o.append(step(arrays=[arr([f"[{x},{y}]" for x, y in a], "sorted by end", hl=[i])], vars={"keep": keep, "lastEnd": le}, check=m, en="Keep if it starts at/after lastEnd.", hi="lastEnd pe/baad shuru ho to rakho.", title=f"[{s},{e}]"))
o.append(step(vars={"answer": f"4 − {keep} = {4 - keep}"}, final=True, en="Remove 1.", hi="1 hatao."))
b = [step(arrays=[arr(["[1,2]", "[1,3]", "[2,3]", "[3,4]"], "sorted by start")], en="Sort by start.", hi="Start se sort.", title="sort"),
     step(arrays=[arr([1, 1, 2, 3], "dp")], check="[2,3] after [1,2] → 2; [3,4] after [2,3] → 3", en="Longest chain ending at each.", hi="Har ek pe sabse lambi chain.", title="dp"),
     step(vars={"answer": "4 − 3 = 1"}, final=True, en="Remove 1.", hi="1 hatao.")]
DRY = {"brute": {"input": "intervals = [[1,2],[2,3],[3,4],[1,3]]", "steps": b}, "optimal": {"input": "intervals = [[1,2],[2,3],[3,4],[1,3]]", "steps": o}}
