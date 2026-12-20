from dryhelp import step, arr
S = list("{[()]}")
o = [step(arrays=[arr(S, "s", ptr={"i": 0}), arr(["{"], "stack")], check="'{' open → push", en="Push.", hi="Push.", title="{"),
     step(arrays=[arr(S, "s", ptr={"i": 2}), arr(["{", "[", "("], "stack")], check="'[' and '(' pushed", en="Push.", hi="Push.", title="[ ("),
     step(arrays=[arr(S, "s", ptr={"i": 3}, ok=[2, 3]), arr(["{", "["], "stack")], check="')' matches top '(' → pop", en="Match.", hi="Match.", title=")"),
     step(arrays=[arr(S, "s", ptr={"i": 4}, ok=[1, 4]), arr(["{"], "stack")], check="']' matches '[' → pop", en="Match.", hi="Match.", title="]"),
     step(arrays=[arr(S, "s", ok=[0, 5]), arr(["∅"], "stack")], vars={"answer": "true"}, final=True, check="'}' matches '{' → stack empty", en="Valid.", hi="Valid.")]
b = [step(arrays=[arr(list("{[()]}"), "s", hl=[2, 3])], check='remove "()"', en="Innermost pair.", hi="Andar ka pair.", title="round 1"),
     step(arrays=[arr(list("{[]}"), "s", hl=[1, 2])], check='remove "[]"', en="Next pair.", hi="Agla pair.", title="round 2"),
     step(arrays=[arr(list("{}"), "s", hl=[0, 1])], check='remove "{}"', en="Last pair.", hi="Last pair.", title="round 3"),
     step(vars={"s": '""', "answer": "true"}, final=True, en="Empty → valid.", hi="Empty → valid.")]
DRY = {"brute": {"input": 's = "{[()]}"', "steps": b}, "optimal": {"input": 's = "{[()]}"', "steps": o}}
