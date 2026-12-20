from dryhelp import step, arr, rec
A = [4, 3, 1]
b = []
for m in range(1, 8):
    s = sum(A[i] for i in range(3) if m >> i & 1)
    hit = s == 4
    b.append(step(arrays=[arr(A, "arr", ok=[i for i in range(3) if m >> i & 1] if hit else None, hl=None if hit else [i for i in range(3) if m >> i & 1])], vars={"sum": s}, check=f"mask {m}: sum {s}" + (" == 4 → true" if hit else ""), en="Found." if hit else "Not 4.", hi="Mila." if hit else "4 nahi.", title=f"mask {m}"))
    if hit: break
b.append(step(vars={"answer": "true"}, final=True, en="Stopped at the first match.", hi="Pehle match pe stop."))
o = [rec(["solve(0, 0)"], extra=[arr(A, "arr", ptr={"i": 0})], check="sum 0 ≠ 4", en="Try pick 4 first.", hi="Pehle 4 pick.", title="start"),
     rec(["solve(0, 0)", "pick 4 → solve(1, 4)"], extra=[arr(A, "arr", ok=[0])], vars={"sum": 4}, check="sum 4 == k → true", en="Success immediately.", hi="Turant success.", title="pick 4"),
     rec(["solve(0, 0)"], vars={"returned": "true"}, check="pick returned true → return true", en="Not-pick is never tried.", hi="Not-pick try hi nahi hota.", title="stop"),
     rec([], vars={"answer": "true"}, final=True, en="2 calls instead of the full tree.", hi="Poore tree ki jagah 2 calls.")]
DRY = {"brute": {"input": "arr = [4, 3, 1], k = 4", "steps": b}, "optimal": {"input": "arr = [4, 3, 1], k = 4", "steps": o}}
