from dryhelp import step, arr
b = []; x = 0
for i in range(4, 9):
    x ^= i
    b.append(step(vars={"i": i, "x": x}, changed=["x"], check=f"x ^= {i} → {x}", en="Loop.", hi="Loop.", title=f"i = {i}"))
b.append(step(vars={"answer": 8}, final=True, en="8.", hi="8."))
o = [step(arrays=[arr([1, 3, 0, 4, 1, 7, 0, 8], "f(1..8)", ok=[2, 7])], check="f(8): 8 % 4 = 0 → 8; f(3): 3 % 4 = 3 → 0", en="Read from the pattern.", hi="Pattern se padho.", title="f values"),
     step(vars={"f(8)": 8, "f(3)": 0, "answer": 8}, final=True, check="8 ^ 0 = 8", en="1..3 cancelled.", hi="1..3 cancel.")]
DRY = {"brute": {"input": "L = 4, R = 8", "steps": b}, "optimal": {"input": "L = 4, R = 8", "steps": o}}
