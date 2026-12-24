from dryhelp import step, arr
H = [1, 2, 3, 6, 2, 3, 4, 7, 8]; G = 3
def sim(title):
    cnt = {}
    for x in H: cnt[x] = cnt.get(x, 0) + 1
    out = []
    while cnt:
        s = min(cnt); grp = []
        for v in range(s, s + G):
            grp.append(v); cnt[v] -= 1
            if cnt[v] == 0: del cnt[v]
        rest = sorted(sum([[k] * c for k, c in cnt.items()], []))
        out.append(step(arrays=[arr(grp, "group", ok=[0, 1, 2]), arr(rest or ["∅"], title)], check=f"start {s} → take {grp}", en="Smallest card starts the group.", hi="Sabse chhota card group shuru.", title=f"start {s}"))
    out.append(step(vars={"answer": "true"}, final=True, en="All cards used.", hi="Saare cards use."))
    return out
DRY = {"brute": {"input": "hand = [1,2,3,6,2,3,4,7,8], groupSize = 3", "steps": sim("left")}, "optimal": {"input": "hand = [1,2,3,6,2,3,4,7,8], groupSize = 3", "steps": sim("map")}}
