from dryhelp import step, arr
import heapq
A = [20, 15, 26, 2, 98, 6]
b = [step(arrays=[arr(A, "arr", hl=[0])], check="smaller distinct than 20: {15, 2, 6} → 3 → rank 4", en="Count smaller distinct values.", hi="Chhoti distinct values gino.", title="i = 0"),
     step(arrays=[arr(A, "arr", hl=[3])], check="smaller than 2: none → rank 1", en="Smallest gets 1.", hi="Sabse chhota 1.", title="i = 3"),
     step(vars={"answer": "[4, 3, 5, 1, 6, 2]"}, final=True, en="Same for all.", hi="Sab ke liye same.")]
def sim():
    h = list(A); heapq.heapify(h); rank = {}; r = 1; out = []
    while h:
        x = heapq.heappop(h)
        if x not in rank: rank[x] = r; r += 1
        out.append(step(vars={"pop": x, "rank": rank[x]}, check=f"{x} → rank {rank[x]}", en="Smallest first.", hi="Chhota pehle.", title=f"pop {x}"))
    out.append(step(arrays=[arr([rank[x] for x in A], "ans")], final=True, en="Read ranks in original order.", hi="Original order me ranks."))
    return out
DRY = {"brute": {"input": "arr = [20, 15, 26, 2, 98, 6]", "steps": b}, "optimal": {"input": "arr = [20, 15, 26, 2, 98, 6]", "steps": sim()}}
