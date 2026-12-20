from dryhelp import step, arr
S = list("a+b*c-d")
st = [("a", [], "a"), ("+", ["+"], "a"), ("b", ["+"], "ab"), ("*", ["+", "*"], "ab"), ("c", ["+", "*"], "abc"), ("-", ["-"], "abc*+"), ("d", ["-"], "abc*+d")]
o = []
for i, (c, stk, out) in enumerate(st):
    chk = {"a": "operand → out", "+": "push +", "b": "operand", "*": "* > + → push", "c": "operand", "-": "pop * (higher), pop + (equal, left-assoc), push −", "d": "operand"}[c]
    o.append(step(arrays=[arr(S, "s", ptr={"i": i}), arr(stk or ["∅"], "stack"), arr(list(out), "ans")], check=chk, en="Scan.", hi="Scan.", title=c))
o.append(step(arrays=[arr(list("abc*+d-"), "ans", ok=list(range(7)))], final=True, check="end: pop −", en='"abc*+d-"', hi='"abc*+d-"'))
DRY = {"optimal": {"input": "a+b*c-d", "steps": o}}
