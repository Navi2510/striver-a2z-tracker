from dryhelp import step, arr
import heapq
L = [[1, 4, 5], [1, 3, 4], [2, 6]]
allv = sorted(sum(L, []))
b = [step(arrays=[arr(sum(L, []), "collected")], en="All values.", hi="Saari values.", title="collect"), step(arrays=[arr(allv, "sorted")], en="Sort and rebuild.", hi="Sort aur rebuild.", title="sort"), step(vars={"answer": str(allv)}, final=True, en="Merged.", hi="Merged.")]
bt = []
res = []
for i, l in enumerate(L):
    res = sorted(res + l)
    bt.append(step(arrays=[arr(res, "res", ok=list(range(len(res))))], check=f"merge list {i + 1} {l}", en="Two-list merge.", hi="Two-list merge.", title=f"list {i + 1}"))
bt.append(step(vars={"answer": str(res)}, final=True, en="Done.", hi="Done."))
def sim():
    h = [(l[0], i, 0) for i, l in enumerate(L) if l]; heapq.heapify(h); ans = []; out = []
    while h:
        v, i, j = heapq.heappop(h); ans.append(v); m = f"pop {v} (list {i + 1})"
        if j + 1 < len(L[i]): heapq.heappush(h, (L[i][j + 1], i, j + 1)); m += f", push its next {L[i][j + 1]}"
        out.append(step(arrays=[arr(sorted(x[0] for x in h) or ["∅"], "heap"), arr(ans, "ans", ok=list(range(len(ans))))], check=m, en="Smallest head goes next.", hi="Sabse chhota head agla.", title=f"step {len(ans)}"))
    out.append(step(vars={"answer": str(ans)}, final=True, en="Merged.", hi="Merged."))
    return out
DRY = {"brute": {"input": "lists = [[1,4,5],[1,3,4],[2,6]]", "steps": b}, "better": {"input": "lists = [[1,4,5],[1,3,4],[2,6]]", "steps": bt}, "optimal": {"input": "lists = [[1,4,5],[1,3,4],[2,6]]", "steps": sim()}}
