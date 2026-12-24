from dryhelp import step, arr
import heapq, bisect
S = [5, 2, 8, 1, 3]
def sim():
    lo = []; hi = []; out = []
    for x in S:
        heapq.heappush(lo, -x); heapq.heappush(hi, -heapq.heappop(lo))
        if len(hi) > len(lo): heapq.heappush(lo, -heapq.heappop(hi))
        med = -lo[0] if len(lo) > len(hi) else (-lo[0] + hi[0]) / 2
        out.append(step(arrays=[arr(sorted(-v for v in lo), "lo (max-heap)", hl=[len(lo) - 1]), arr(sorted(hi) or ["∅"], "hi (min-heap)", hl=[0] if hi else [])], vars={"median": med}, check=f"add {x}: lo → hi → rebalance", en="Lower half | upper half.", hi="Lower half | upper half.", title=f"add {x}"))
    out.append(step(vars={"answer": "median 3 after 5, 2, 8, 1, 3"}, final=True, en="Sorted 1 2 3 5 8 → 3.", hi="Sorted 1 2 3 5 8 → 3."))
    return out
b = []; L = []
for x in S:
    bisect.insort(L, x); n = len(L); med = L[n // 2] if n % 2 else (L[n // 2 - 1] + L[n // 2]) / 2
    b.append(step(arrays=[arr(L, "sorted", hl=[n // 2] if n % 2 else [n // 2 - 1, n // 2])], vars={"median": med}, check=f"insert {x}", en="Read the middle.", hi="Beech padho.", title=f"add {x}"))
b.append(step(vars={"answer": 3}, final=True, en="Done.", hi="Done."))
DRY = {"brute": {"input": "add 5, 2, 8, 1, 3 (median after each)", "steps": b}, "optimal": {"input": "add 5, 2, 8, 1, 3 (median after each)", "steps": sim()}}
