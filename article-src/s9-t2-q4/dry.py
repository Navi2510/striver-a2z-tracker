from dryhelp import step, arr
o = [step(arrays=[arr(["a", "b"], "stack")], check="a, b pushed", en="Left to right.", hi="Left se right.", title="a b"),
     step(arrays=[arr(["+ab"], "stack", ok=[0])], check="'+': b = b, a = a → +ab", en="Combine.", hi="Combine.", title="+"),
     step(arrays=[arr(["+ab", "-cd"], "stack", ok=[1])], check="c, d pushed; '-' → -cd", en="Combine.", hi="Combine.", title="-"),
     step(arrays=[arr(["*+ab-cd"], "stack", ok=[0])], final=True, check="'*': right = -cd, left = +ab", en="Done.", hi="Done.")]
DRY = {"optimal": {"input": "ab+cd-*", "steps": o}}
