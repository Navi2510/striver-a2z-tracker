from dryhelp import step, arr
S = "(*))"
o = []; lo = hi = 0
for i, c in enumerate(S):
    if c == '(': lo += 1; hi += 1
    elif c == ')': lo -= 1; hi -= 1
    else: lo -= 1; hi += 1
    cl = lo < 0; lo = max(lo, 0)
    o.append(step(arrays=[arr(list(S), "s", hl=[i])], vars={"min": lo, "max": hi}, check=f"'{c}'" + (" → min clamped to 0" if cl else ""), en="Update the range.", hi="Range update.", title=f"i = {i}"))
o.append(step(vars={"answer": "true (min == 0)"}, final=True, en="Zero open is reachable.", hi="Zero open reachable."))
b = [step(arrays=[arr(list(S), "s", hl=[0])], vars={"open": 1}, check="( → open 1", en="Forced.", hi="Fixed.", title="i = 0"),
     step(arrays=[arr(list(S), "s", hl=[1])], vars={"branches": "open 2 | 0 | 1"}, check="* → three branches", en="Try (, ), empty.", hi="(, ), khaali try.", title="i = 1"),
     step(arrays=[arr(list(S), "s", hl=[2, 3])], vars={"open 2 branch": "2 → 1 → 0 ✓"}, check="first branch (* = '(') ends at 0", en="Found a valid choice.", hi="Valid choice mili.", title="i = 2, 3"),
     step(vars={"answer": "true"}, final=True, en="(()).", hi="(()).")]
DRY = {"brute": {"input": 's = "(*))"', "steps": b}, "better": {"input": 's = "(*))"', "steps": b}, "optimal": {"input": 's = "(*))"', "steps": o}}
