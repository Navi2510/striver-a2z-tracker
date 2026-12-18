from dryhelp import step
iv = sorted([[1,3],[8,10],[2,6],[9,9],[15,18]]); ans = []; o = []
for c in iv:
    if not ans or c[0] > ans[-1][1]:
        ans.append(c[:]); chk = f"{c[0]} > last end → new"; en, hi = "No overlap: new interval.", "Overlap nahi: naya interval."
    else:
        old = ans[-1][1]; ans[-1][1] = max(old, c[1]); chk = f"{c[0]} <= {old} → end = max({old}, {c[1]}) = {ans[-1][1]}"; en, hi = "Overlap: extend.", "Overlap: badhao."
    o.append(step(vars={"cur": str(c), "ans": str(ans)}, changed=["ans"], check=chk, en=en, hi=hi, title=f"cur = {c}"))
o.append(step(vars={"answer": str(ans)}, final=True, en="Done.", hi="Ho gaya."))
b = [step(vars={"sorted": str(iv)}, en="Sorted by start.", hi="Start se sorted.", title="sort"),
     step(vars={"i": 0, "end": 6}, check="[2,6] starts at 2 <= 3 → end 6; [8,10] starts at 8 > 6 → stop", en="Interval 0 swallows interval 1.", hi="Interval 0 ne 1 ko nigal liya.", title="i = 0"),
     step(vars={"i": 1}, check="end 6 <= last end 6 → skip", en="Already covered.", hi="Pehle se cover.", title="i = 1"),
     step(vars={"i": 2, "end": 10}, check="[9,9] starts 9 <= 10 → end 10; [15,18] > 10 → stop", en="[8,10] absorbs [9,9].", hi="[8,10] ne [9,9] absorb kiya.", title="i = 2"),
     step(vars={"answer": str(ans)}, final=True, en="i = 3 skipped (covered), i = 4 new.", hi="i = 3 skip (cover), i = 4 naya.")]
I = "intervals = [[1,3],[8,10],[2,6],[9,9],[15,18]]"
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
