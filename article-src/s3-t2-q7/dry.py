from dryhelp import step, arr
A = [3, 1, -2, -5, 2, -4]
pos = [x for x in A if x > 0]; neg = [x for x in A if x < 0]
b = [step(arrays=[arr(A, "nums"), arr(pos, "pos", ok=[0, 1, 2]), arr(neg, "neg", ok=[0, 1, 2])], en="Split by sign (order kept).", hi="Sign se baanto (order same).", title="split")]
res = A[:]
for i in range(3):
    res[2 * i] = pos[i]; res[2 * i + 1] = neg[i]
    b.append(step(arrays=[arr(res, "nums", hl=[2 * i, 2 * i + 1], ok=list(range(2 * i))), arr(pos, "pos", hl=[i]), arr(neg, "neg", hl=[i])], check=f"nums[{2*i}] = {pos[i]}, nums[{2*i+1}] = {neg[i]}", en="Place the next pair.", hi="Agla pair rakho.", title=f"i = {i}"))
b.append(step(res, name="nums", ok=list(range(6)), final=True, en=f"Result {res}.", hi=f"Result {res}."))
ans = ["_"] * 6; p, q = 0, 1; o = []
for i, x in enumerate(A):
    if x > 0: ans[p] = x; w = p; p += 2
    else: ans[q] = x; w = q; q += 2
    o.append(step(arrays=[arr(A, "nums", ptr={"i": i}, hl=[i]), arr(ans, "ans", hl=[w])], vars={"posIndex": p, "negIndex": q}, check=f"{x} {'> 0' if x > 0 else '< 0'} → ans[{w}]", en=f"Write {x} at index {w}.", hi=f"{x} ko index {w} pe likho.", title=f"i = {i}"))
o.append(step(ans, name="ans", ok=list(range(6)), final=True, en=f"Result {ans}.", hi=f"Result {ans}."))
DRY = {"brute": {"input": "nums = [3, 1, -2, -5, 2, -4]", "steps": b}, "optimal": {"input": "nums = [3, 1, -2, -5, 2, -4]", "steps": o}}
