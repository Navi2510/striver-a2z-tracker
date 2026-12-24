from dryhelp import step, arr
import heapq
A = [4, 3, 2, 6]
def sim(name):
    h = list(A); heapq.heapify(h); cost = 0; out = []
    while len(h) > 1:
        a = heapq.heappop(h); b = heapq.heappop(h); cost += a + b; heapq.heappush(h, a + b)
        out.append(step(arrays=[arr(sorted(h), name, hl=[sorted(h).index(a + b)])], vars={"cost": cost}, check=f"{a} + {b} = {a + b}", en="Join the two shortest.", hi="Do sabse chhoti jodo.", title=f"join {a}, {b}"))
    out.append(step(vars={"answer": cost}, final=True, en="29.", hi="29."))
    return out
DRY = {"brute": {"input": "arr = [4, 3, 2, 6]", "steps": sim("sorted list")}, "optimal": {"input": "arr = [4, 3, 2, 6]", "steps": sim("min-heap")}}
