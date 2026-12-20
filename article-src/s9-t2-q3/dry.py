from dryhelp import step, arr
o = [step(arrays=[arr(["d", "c"], "stack")], check="d, c pushed", en="From the right.", hi="Right se.", title="d c"),
     step(arrays=[arr(["cd-"], "stack", ok=[0])], check="'-' → c + d + '-'", en="Combine.", hi="Combine.", title="-"),
     step(arrays=[arr(["cd-", "ab+"], "stack", ok=[1])], check="b, a pushed; '+' → ab+", en="Combine.", hi="Combine.", title="+"),
     step(arrays=[arr(["ab+cd-*"], "stack", ok=[0])], final=True, check="'*' → ab+ + cd- + *", en="Done.", hi="Done.")]
DRY = {"optimal": {"input": "*+ab-cd", "steps": o}}
