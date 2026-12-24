from dryhelp import step, arr
import heapq
A = [6, 5, 3, 2, 8, 10, 9]; K = 3
b = [step(arrays=[arr(sorted(A), "sorted")], en="Plain sort.", hi="Seedha sort.", title="sort"), step(vars={"answer": str(sorted(A))}, final=True, en="Done.", hi="Done.")]
def sim():
    h = []; ans = []; out = []
    for x in A:
        heapq.heappush(h, x); m = f"push {x}"
        if len(h) > K: p = heapq.heappop(h); ans.append(p); m += f" → size {K + 1} → pop {p}"
        out.append(step(arrays=[arr(sorted(h), "heap", hl=[0]), arr(ans or ["∅"], "ans", ok=list(range(len(ans))))], check=m, en="Pop the min once the window has k + 1.", hi="Window k + 1 hote hi min pop.", title=f"x = {x}"))
    while h: ans.append(heapq.heappop(h))
    out.append(step(arrays=[arr(ans, "ans", ok=list(range(len(ans))))], check="drain the rest", en="Sorted.", hi="Sorted.", final=True))
    return out
DRY = {"brute": {"input": "arr = [6, 5, 3, 2, 8, 10, 9], k = 3", "steps": b}, "optimal": {"input": "arr = [6, 5, 3, 2, 8, 10, 9], k = 3", "steps": sim()}}
