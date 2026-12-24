from dryhelp import step, arr
import heapq
A = [1, 4, 2, 3]; Bv = [2, 5, 1, 6]; K = 4
def br():
    s = sorted([x + y for x in A for y in Bv], reverse=True)
    return [step(arrays=[arr(s, "all sums desc", ok=list(range(K)))], en="16 sums sorted.", hi="16 sums sort.", title="all sums"), step(vars={"answer": str(s[:K])}, final=True, en="First 4.", hi="Pehle 4.")]
def sim():
    a = sorted(A, reverse=True); b = sorted(Bv, reverse=True)
    h = [(-(a[0] + b[0]), 0, 0)]; seen = {(0, 0)}; res = []
    out = [step(arrays=[arr(a, "a desc"), arr(b, "b desc")], check="push (0,0) = 10", en="Sort both descending.", hi="Dono descending.", title="sort")]
    for _ in range(K):
        s, i, j = heapq.heappop(h); res.append(-s); pushed = []
        for x, y in ((i + 1, j), (i, j + 1)):
            if x < len(a) and y < len(b) and (x, y) not in seen:
                seen.add((x, y)); heapq.heappush(h, (-(a[x] + b[y]), x, y)); pushed.append(f"({x},{y})={a[x] + b[y]}")
        out.append(step(arrays=[arr(res, "res", ok=list(range(len(res))))], vars={"popped": f"({i},{j}) = {-s}"}, check="push " + ", ".join(pushed) if pushed else "nothing new", en="Next candidates: right and down.", hi="Agle candidates: right aur neeche.", title=f"pop {-s}"))
    out.append(step(vars={"answer": str(res)}, final=True, en="Top 4 sums.", hi="Top 4 sums."))
    return out
DRY = {"brute": {"input": "a = [1, 4, 2, 3], b = [2, 5, 1, 6], k = 4", "steps": br()}, "optimal": {"input": "a = [1, 4, 2, 3], b = [2, 5, 1, 6], k = 4", "steps": sim()}}
