from dryhelp import step, arr
b = [step(vars={"n": v}, changed=["n"], check=f"even → n = {v}", en="Divide by 2.", hi="2 se divide.", title=f"n = {v}") for v in [8, 4, 2, 1]]
b.append(step(vars={"answer": "true"}, final=True, check="n == 1", en="Only 2s.", hi="Sirf 2s."))
o = [step(arrays=[arr(list("10000"), "n = 16", ok=[0]), arr(list("01111"), "n − 1 = 15")], check="16 & 15 = 0", vars={"answer": "true"}, en="One set bit.", hi="Ek set bit.", title="16"),
     step(arrays=[arr(list("1100"), "n = 12", hl=[0, 1]), arr(list("1011"), "n − 1 = 11"), arr(list("1000"), "n & (n−1)", hl=[0])], vars={"answer": "false"}, final=True, check="8 ≠ 0", en="A second set bit survives.", hi="Doosri set bit bachi.")]
DRY = {"brute": {"input": "n = 16", "steps": b}, "optimal": {"input": "n = 16 and n = 12", "steps": o}}
