from dryhelp import step, arr
import heapq
from collections import deque
T = "AAABBB"; N = 2
def sim():
    cnt = {}
    for c in T: cnt[c] = cnt.get(c, 0) + 1
    h = [(-v, k) for k, v in cnt.items()]; heapq.heapify(h); q = deque(); t = 0; out = []; sched = []
    while h or q:
        t += 1
        if h:
            v, k = heapq.heappop(h); v = -v - 1; sched.append(k)
            if v > 0: q.append((v, k, t + N))
        else: sched.append("_")
        if q and q[0][2] == t: v, k, _ = q.popleft(); heapq.heappush(h, (-v, k))
        out.append(step(arrays=[arr(sched, "timeline", hl=[len(sched) - 1])], vars={"time": t}, check="ran " + sched[-1], en="Biggest pile runs; others cool down.", hi="Sabse bada pile chalta; baaki cooldown.", title=f"t = {t}"))
    out.append(step(vars={"answer": t}, final=True, en="8.", hi="8."))
    return out
o = [step(vars={"A": 3, "B": 3}, en="Count.", hi="Gino.", title="count"),
     step(vars={"maxF": 3, "countMax": 2}, check="A and B both appear 3 times", en="Most frequent.", hi="Sabse frequent.", title="max"),
     step(vars={"(maxF − 1)(n + 1) + countMax": "2·3 + 2 = 8", "tasks": 6}, check="max(8, 6) = 8", en="Formula.", hi="Formula.", title="formula"),
     step(vars={"answer": 8}, final=True, en="8.", hi="8.")]
DRY = {"brute": {"input": 'tasks = "AAABBB", n = 2', "steps": sim()}, "optimal": {"input": 'tasks = "AAABBB", n = 2', "steps": o}}
