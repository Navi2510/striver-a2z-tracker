from dryhelp import step, arr
import heapq
Dl = [4, 1, 1, 1]; P = [20, 10, 40, 30]
b = [step(arrays=[arr(["(4,20)", "(1,10)", "(1,40)", "(1,30)"], "jobs (d,p)")], en="Jobs.", hi="Jobs.", title="input"),
     step(arrays=[arr(["(1,40)", "(1,30)", "(4,20)", "(1,10)"], "by profit desc")], en="Sort by profit.", hi="Profit se sort.", title="sort"),
     step(arrays=[arr(["40", "-", "-", "-"], "days 1..4", ok=[0])], check="40 → day 1", en="Latest free ≤ 1.", hi="1 tak aakhri free.", title="job 40"),
     step(arrays=[arr(["40", "-", "-", "-"], "days 1..4")], check="30 → day 1 taken → skip", en="No free day.", hi="Free din nahi.", title="job 30"),
     step(arrays=[arr(["40", "-", "-", "20"], "days 1..4", ok=[0, 3])], check="20 → day 4", en="Latest free ≤ 4.", hi="4 tak aakhri free.", title="job 20"),
     step(arrays=[arr(["40", "-", "-", "20"], "days 1..4")], check="10 → day 1 taken → skip", en="Skip.", hi="Skip.", title="job 10"),
     step(vars={"answer": "[2, 60]"}, final=True, en="2 jobs, 60.", hi="2 jobs, 60.")]
idx = sorted(range(4), key=lambda i: Dl[i]); h = []; o = []
for i in idx:
    heapq.heappush(h, P[i]); m = f"push {P[i]}"
    if len(h) > Dl[i]: m += f", size {len(h)} > deadline {Dl[i]} → pop {heapq.heappop(h)}"
    o.append(step(arrays=[arr(sorted(h), "min-heap", hl=[0])], vars={"deadline": Dl[i]}, check=m, en="Keep the best set that fits.", hi="Fit hone wala best set.", title=f"job ({Dl[i]},{P[i]})"))
o.append(step(vars={"answer": f"[{len(h)}, {sum(h)}]"}, final=True, en="2 jobs, 60.", hi="2 jobs, 60."))
DRY = {"brute": {"input": "deadline = [4, 1, 1, 1], profit = [20, 10, 40, 30]", "steps": b}, "optimal": {"input": "deadline = [4, 1, 1, 1], profit = [20, 10, 40, 30]", "steps": o}}
