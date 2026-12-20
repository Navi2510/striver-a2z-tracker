from dryhelp import step, arr
S = list("*+ab-cd")
o = [step(arrays=[arr(S, "s", ptr={"i": 6}), arr(["d"], "stack")], check="d → push", en="From the right.", hi="Right se.", title="d"),
     step(arrays=[arr(S, "s", ptr={"i": 5}), arr(["d", "c"], "stack")], check="c → push", en="Push.", hi="Push.", title="c"),
     step(arrays=[arr(S, "s", ptr={"i": 4}), arr(["(c-d)"], "stack", ok=[0])], check="'-': a = c, b = d → (c-d)", en="Wrap.", hi="Wrap.", title="-"),
     step(arrays=[arr(S, "s", ptr={"i": 1}), arr(["(c-d)", "(a+b)"], "stack", ok=[1])], check="b, a pushed; '+' → (a+b)", en="Wrap.", hi="Wrap.", title="+"),
     step(arrays=[arr(["((a+b)*(c-d))"], "stack", ok=[0])], final=True, check="'*': a = (a+b), b = (c-d)", en="Done.", hi="Done.")]
DRY = {"optimal": {"input": "*+ab-cd", "steps": o}}
