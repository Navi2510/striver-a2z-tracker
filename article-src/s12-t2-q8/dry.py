from dryhelp import step, arr
P = [1, 2, 1, 4, 2, 3, 5]; C = 3
def sim(name):
    m = []; f = 0; out = []
    for p in P:
        if p in m: m.remove(p); msg = f"{p} hit → move to recent end"
        else:
            f += 1; msg = f"{p} miss → fault"
            if len(m) == C: msg += f", evict {m.pop(0)}"
        m.append(p)
        out.append(step(arrays=[arr(m, name, hl=[len(m) - 1])], vars={"faults": f}, check=msg, en="Left = least recent.", hi="Left = sabse purana.", title=f"page {p}"))
    out.append(step(vars={"answer": f}, final=True, en="5 faults.", hi="5 faults."))
    return out
DRY = {"brute": {"input": "pages = [1, 2, 1, 4, 2, 3, 5], C = 3", "steps": sim("list")}, "optimal": {"input": "pages = [1, 2, 1, 4, 2, 3, 5], C = 3", "steps": sim("LinkedHashSet")}}
