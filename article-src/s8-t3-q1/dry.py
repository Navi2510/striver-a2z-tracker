from dryhelp import step, arr
o = [step(vars={"i": 2, "n": 15}, changed=["n"], check="2 | 60 → add 2; 60 → 30 → 15", en="Divide 2 out.", hi="2 poora nikalo.", title="i = 2"),
     step(vars={"i": 3, "n": 5}, changed=["n"], check="3 | 15 → add 3; 15 → 5", en="Divide 3 out.", hi="3 nikalo.", title="i = 3"),
     step(vars={"i": 4, "n": 5}, check="4·4 = 16 > 5 → stop loop", en="Past √n.", hi="√n ke paar.", title="stop"),
     step(arrays=[arr([2, 3, 5], "factors", ok=[2])], final=True, check="leftover 5 > 1 → add", en="[2, 3, 5]", hi="[2, 3, 5]")]
b = [step(arrays=[arr([2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60], "divisors of 60 (≥2)", ok=[0, 1, 3], hl=[2, 4, 5, 6, 7, 8, 9, 10])], check="keep only prime divisors", en="Each divisor tested for primality.", hi="Har divisor ka prime test.", title="test"),
     step(arrays=[arr([2, 3, 5], "factors")], final=True, en="[2, 3, 5]", hi="[2, 3, 5]")]
DRY = {"brute": {"input": "n = 60", "steps": b}, "better": {"input": "n = 60", "steps": o[:2] + [o[-1]]}, "optimal": {"input": "n = 60", "steps": o}}
