from dryhelp import step, arr
b = [step(vars={"n": 7, "n % 2": 1}, final=True, check="1 != 0 → odd", en="Remainder 1.", hi="Remainder 1.")]
o = [step(arrays=[arr(list("0111"), "7", ok=[3]), arr(list("0001"), "1")], check="7 & 1 = 1", en="Last bit 1 → odd.", hi="Last bit 1 → odd.", title="7"),
     step(arrays=[arr(list("1010"), "10", hl=[3]), arr(list("0001"), "1")], vars={"answer": "7 odd, 10 even"}, final=True, check="10 & 1 = 0", en="Last bit 0 → even.", hi="Last bit 0 → even.")]
DRY = {"brute": {"input": "n = 7", "steps": b}, "optimal": {"input": "n = 7 and n = 10", "steps": o}}
