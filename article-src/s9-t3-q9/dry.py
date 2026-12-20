from dryhelp import step, arr
o = []; st = []; k = 3
for c in "1432219":
    p = []
    while k and st and st[-1] > c: p.append(st.pop()); k -= 1
    st.append(c)
    o.append(step(arrays=[arr(list(st), "stack", ok=[len(st) - 1])], vars={"k": k}, changed=["k"] if p else None, check=(f"pop {p} (> {c}); " if p else "") + f"push {c}", en="Keep it increasing.", hi="Increasing rakho.", title=c))
o.append(step(arrays=[arr(list("1219"), "answer")], final=True, check="k = 0, no leading zeros", en='"1219"', hi='"1219"'))
DRY = {"optimal": {"input": 'num = "1432219", k = 3', "steps": o}}
