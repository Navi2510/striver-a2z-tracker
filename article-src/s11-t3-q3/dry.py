from dryhelp import step, arr
import heapq
K = 3; N = [4, 5, 8, 2]; ADD = [3, 5, 10, 9, 4]
def sim():
    h = []
    for x in N:
        heapq.heappush(h, x)
        if len(h) > K: heapq.heappop(h)
    out = [step(arrays=[arr(sorted(h), "heap", hl=[0])], check="constructor: 2 popped, keep 4 5 8", en="Top k only.", hi="Sirf top k.", title="init")]
    for v in ADD:
        heapq.heappush(h, v); m = f"push {v}"
        if len(h) > K: p = heapq.heappop(h); m += f", pop {p}"
        out.append(step(arrays=[arr(sorted(h), "heap", hl=[0])], vars={"return": h[0]}, check=m, en="Top = k-th largest.", hi="Top = k-th largest.", title=f"add {v}"))
    out.append(step(vars={"outputs": "4, 5, 5, 8, 8"}, final=True, en="Matches.", hi="Match."))
    return out
b = []
L = sorted(N)
for v in ADD:
    L = sorted(L + [v])
    b.append(step(arrays=[arr(L, "sorted", ok=[len(L) - K])], vars={"return": L[-K]}, check=f"insert {v}, read index size − k = {len(L) - K}", en="Insert in place.", hi="Jagah pe insert.", title=f"add {v}"))
b.append(step(vars={"outputs": "4, 5, 5, 8, 8"}, final=True, en="Matches.", hi="Match."))
DRY = {"brute": {"input": "k = 3, nums = [4, 5, 8, 2]; add 3, 5, 10, 9, 4", "steps": b}, "optimal": {"input": "k = 3, nums = [4, 5, 8, 2]; add 3, 5, 10, 9, 4", "steps": sim()}}
