from dryhelp import step
A = [-2, 1, -3, 4, -1, 2, 1, -5, 4]; n = len(A)
b = [step(A, ptr={"i": 3, "j": 6}, hl=[3, 4, 5, 6], vars={"sum": 6}, check="sum(nums[3..6]) = 4-1+2+1 = 6", en="The best of all ~45 subarrays (each summed with a third loop).", hi="~45 subarrays me sabse accha (har ek teesre loop se joda).", title="best found"),
     step(A, ok=[3, 4, 5, 6], vars={"answer": 6}, final=True, en="Return 6.", hi="6 return.")]
bt = []
for i in [0, 3]:
    s_ = 0
    for j in range(i, n):
        s_ += A[j]
        if i == 3 or j < 2:
            bt.append(step(A, ptr={"i": i, "j": j}, hl=list(range(i, j + 1)), vars={"sum": s_}, changed=["sum"], check=f"sum += {A[j]} → {s_}", en=f"Subarray [{i}..{j}] = {s_}.", hi=f"Subarray [{i}..{j}] = {s_}.", title=f"i={i}, j={j}"))
bt.append(step(A, ok=[3, 4, 5, 6], vars={"answer": 6}, final=True, en="Best over all starts = 6 (only starts 0 and 3 shown).", hi="Saare starts me best = 6 (sirf start 0 aur 3 dikhaye).", title=None))
o = []; s_ = 0; mx = None
for i, x in enumerate(A):
    s_ += x; old = mx; mx = s_ if mx is None else max(mx, s_)
    chk = f"sum += {x} → {s_}; maxi = {mx}"
    note_en = f"sum = {s_}" + (f", new best {mx}" if mx != old else "")
    note_hi = f"sum = {s_}" + (f", naya best {mx}" if mx != old else "")
    if s_ < 0:
        chk += " · sum < 0 → reset"; s_ = 0; note_en += "; negative → reset to 0."; note_hi += "; negative → 0 pe reset."
    o.append(step(A, ptr={"i": i}, hl=[i], vars={"sum": s_, "maxi": mx}, changed=["sum"] + (["maxi"] if mx != old else []), check=chk, en=note_en, hi=note_hi, title=f"i = {i}"))
o.append(step(A, ok=[3, 4, 5, 6], vars={"answer": mx}, final=True, en="Return 6.", hi="6 return."))
I = "nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": bt}, "optimal": {"input": I, "steps": o}}
