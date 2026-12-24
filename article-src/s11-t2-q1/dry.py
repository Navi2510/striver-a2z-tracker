from dryhelp import step, arr
import heapq
A = [3, 2, 1, 5, 6, 4]; K = 2
b = [step(arrays=[arr(sorted(A), "sorted", ok=[len(A) - K])], vars={"n - k": len(A) - K}, en="Index 4 → 5.", hi="Index 4 → 5.", title="sort"), step(vars={"answer": 5}, final=True, en="5.", hi="5.")]
bt = [step(arrays=[arr(sorted(A, reverse=True), "max-heap order", hl=[0])], check="top 6", en="Max-heap of all.", hi="Sab ka max-heap.", title="build"),
      step(arrays=[arr(sorted(A, reverse=True)[1:], "after 1 pop", ok=[0])], check="popped 6 (k − 1 = 1 time) → top 5", en="Top is the answer.", hi="Top = answer.", title="pop"),
      step(vars={"answer": 5}, final=True, en="5.", hi="5.")]
def sim():
    h = []; out = []
    for x in A:
        heapq.heappush(h, x); m = f"push {x}"
        if len(h) > K: p = heapq.heappop(h); m += f", size {K + 1} > k → pop {p}"
        out.append(step(arrays=[arr(sorted(h), "min-heap", hl=[0])], vars={"top": h[0]}, check=m, en="Keep the k biggest.", hi="k sabse bade rakho.", title=f"x = {x}"))
    out.append(step(vars={"answer": h[0]}, final=True, en="Top = 2nd largest = 5.", hi="Top = 2nd largest = 5."))
    return out
DRY = {"brute": {"input": "nums = [3, 2, 1, 5, 6, 4], k = 2", "steps": b}, "better": {"input": "nums = [3, 2, 1, 5, 6, 4], k = 2", "steps": bt}, "optimal": {"input": "nums = [3, 2, 1, 5, 6, 4], k = 2", "steps": sim()}}
