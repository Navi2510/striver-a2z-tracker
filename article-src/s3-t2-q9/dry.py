from dryhelp import step
A = [10, 22, 12, 3, 0, 6]
b = []
for i, x in enumerate(A):
    big = next((j for j in range(i + 1, 6) if A[j] > x), None)
    b.append(step(A, ptr={"i": i} if big is None else {"i": i, "j": big}, hl=[i] + ([big] if big is not None else []), check=(f"arr[{big}]={A[big]} > {x} → not a leader" if big is not None else f"nothing on the right is bigger → leader"), en=("Not a leader." if big is not None else f"{x} is a leader."), hi=("Leader nahi." if big is not None else f"{x} leader hai."), title=f"i = {i}"))
b.append(step(A, ok=[1, 2, 5], vars={"answer": "[22, 12, 6]"}, final=True, en="Leaders in order.", hi="Order me leaders."))
o = []; mx = None; res = []
for i in range(5, -1, -1):
    lead = mx is None or A[i] >= mx
    if lead: res.append(A[i])
    old = mx; mx = A[i] if mx is None else max(mx, A[i])
    o.append(step(A, ptr={"i": i}, hl=[i], vars={"maxi": mx, "collected": str(res)}, changed=["collected"] if lead else None, check=(f"{A[i]} >= {old if old is not None else '-inf'} ✅" if lead else f"{A[i]} >= {old} ❌"), en=("Leader." if lead else "Smaller than something on its right."), hi=("Leader." if lead else "Right me koi bada hai."), title=f"i = {i}"))
o.append(step(A, ok=[1, 2, 5], vars={"answer": "[22, 12, 6]"}, check="reverse [6, 12, 22]", final=True, en="Reverse to original order.", hi="Original order ke liye reverse."))
DRY = {"brute": {"input": "arr = [10, 22, 12, 3, 0, 6]", "steps": b}, "optimal": {"input": "arr = [10, 22, 12, 3, 0, 6]", "steps": o}}
