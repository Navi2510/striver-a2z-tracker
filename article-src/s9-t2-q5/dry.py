from dryhelp import step, arr
o = [step(arrays=[arr(["a", "b"], "stack")], check="push a, b", en="Operands.", hi="Operands.", title="a b"),
     step(arrays=[arr(["(a*b)"], "stack", ok=[0])], check="'*' → (a*b)", en="Wrap.", hi="Wrap.", title="*"),
     step(arrays=[arr(["(a*b)", "c"], "stack")], check="push c", en="Operand.", hi="Operand.", title="c"),
     step(arrays=[arr(["((a*b)+c)"], "stack", ok=[0])], final=True, check="'+' → ((a*b)+c)", en="Done.", hi="Done.")]
DRY = {"optimal": {"input": "ab*c+", "steps": o}}
