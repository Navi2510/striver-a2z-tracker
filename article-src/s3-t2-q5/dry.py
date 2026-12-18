from dryhelp import step
A = [-2, 1, -3, 4, -1, 2, 1, -5, 4]; s_ = 0; mx = None; st = 0; bs = be = 0; o = []
for i, x in enumerate(A):
    if s_ == 0: st = i
    s_ += x
    new = mx is None or s_ > mx
    if new: mx, bs, be = s_, st, i
    o.append(step(A, ptr={"start": st, "i": i} if st != i else {"start,i": i}, hl=list(range(st, i + 1)), vars={"sum": s_, "maxi": mx, "best": f"[{bs}..{be}]"}, changed=(["maxi", "best"] if new else ["sum"]), check=("new best → save (start, i)" if new else f"sum = {s_}") + (" · sum < 0 → reset" if s_ < 0 else ""), en=("New best subarray." if new else "Not better.") + (" Reset." if s_ < 0 else ""), hi=("Naya best subarray." if new else "Behtar nahi.") + (" Reset." if s_ < 0 else ""), title=f"i = {i}"))
    if s_ < 0: s_ = 0
o.append(step(A, ok=list(range(bs, be + 1)), vars={"answer": str(A[bs:be+1])}, final=True, en="Return [4, -1, 2, 1].", hi="[4, -1, 2, 1] return."))
DRY = {"optimal": {"input": "nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]", "steps": o}}
