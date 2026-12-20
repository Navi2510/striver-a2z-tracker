from dryhelp import step, rec
b = [step(vars={"i": i, "ans": 2 ** i}, changed=["ans"], check=f"ans = {2 ** (i - 1)} × 2 = {2 ** i}", en="One more multiplication.", hi="Ek aur multiplication.", title=f"i = {i}") for i in range(1, 6)]
b.append(step(vars={"answer": 32}, final=True, en="5 multiplications for 2^5 (n of them in general).", hi="2^5 ke liye 5 multiplications (general me n)."))
o = [rec(["p(2,10)"], check="10 → need p(2,5)", en="Halve n.", hi="n aadha karo.", title="call"),
     rec(["p(2,10)", "p(2,5)"], check="5 → need p(2,2)", en="Halve again (5/2 = 2).", hi="Phir aadha (5/2 = 2).", title="call"),
     rec(["p(2,10)", "p(2,5)", "p(2,2)"], check="2 → need p(2,1)", en="Halve.", hi="Aadha.", title="call"),
     rec(["p(2,10)", "p(2,5)", "p(2,2)", "p(2,1)"], check="1 → need p(2,0)", en="Halve.", hi="Aadha.", title="call"),
     rec(["p(2,10)", "p(2,5)", "p(2,2)", "p(2,1)", "p(2,0)"], check="n = 0 → return 1", en="Base case.", hi="Base case.", title="base"),
     rec(["p(2,10)", "p(2,5)", "p(2,2)", "p(2,1)"], vars={"half": 1, "ret": 2}, check="odd: 1 × 1 × 2 = 2", en="2^1 = 2", hi="2^1 = 2", title="return"),
     rec(["p(2,10)", "p(2,5)", "p(2,2)"], vars={"half": 2, "ret": 4}, check="even: 2 × 2 = 4", en="2^2 = 4", hi="2^2 = 4", title="return"),
     rec(["p(2,10)", "p(2,5)"], vars={"half": 4, "ret": 32}, check="odd: 4 × 4 × 2 = 32", en="2^5 = 32", hi="2^5 = 32", title="return"),
     rec(["p(2,10)"], vars={"half": 32, "ret": 1024}, check="even: 32 × 32 = 1024", en="2^10 = 1024", hi="2^10 = 1024", title="return"),
     rec([], vars={"answer": 1024.0}, final=True, en="5 calls instead of 10 multiplications.", hi="10 multiplications ki jagah 5 calls.")]
DRY = {"brute": {"input": "x = 2, n = 5", "steps": b}, "optimal": {"input": "x = 2, n = 10", "steps": o}}
