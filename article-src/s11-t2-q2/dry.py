from dryhelp import step, arr
import heapq
A = [7, 10, 4, 3, 20, 15]; K = 3
b = [step(arrays=[arr(sorted(A), "sorted", ok=[K - 1])], en="Index 2.", hi="Index 2.", title="sort"), step(vars={"answer": 7}, final=True, en="7.", hi="7.")]
def sim():
    h = []; out = []
    for x in A:
        heapq.heappush(h, -x); m = f"push {x}"
        if len(h) > K: p = -heapq.heappop(h); m += f", size {K + 1} → pop biggest {p}"
        out.append(step(arrays=[arr(sorted(-v for v in h), "max-heap (values)", hl=[len(h) - 1])], vars={"top": -h[0]}, check=m, en="Keep the k smallest.", hi="k sabse chhote rakho.", title=f"x = {x}"))
    out.append(step(vars={"answer": -h[0]}, final=True, en="Top = 7.", hi="Top = 7."))
    return out
DRY = {"brute": {"input": "arr = [7, 10, 4, 3, 20, 15], k = 3", "steps": b}, "optimal": {"input": "arr = [7, 10, 4, 3, 20, 15], k = 3", "steps": sim()}}
