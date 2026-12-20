from dryhelp import step, rec
b = []; ans = 1
for i in range(5):
    m = 5 if i % 2 == 0 else 4; ans *= m
    b.append(step(vars={"i": i, "ans": ans}, changed=["ans"], check=f"index {i} {'even → ×5' if m == 5 else 'odd → ×4'}", en="Multiply the choices.", hi="Choices multiply.", title=f"i = {i}"))
b.append(step(vars={"answer": 2000}, final=True, en="5·4·5·4·5 = 2000", hi="5·4·5·4·5 = 2000"))
o = [step(vars={"even": 3, "odd": 2}, check="even = (5+1)/2 = 3, odd = 5/2 = 2", en="Count positions.", hi="Positions count.", title="split"),
     rec(["p(5,3)", "p(5,1)", "p(5,0)"], check="p(5,0) = 1", en="Fast power for 5^3.", hi="5^3 ke liye fast power.", title="5^3"),
     rec(["p(5,3)", "p(5,1)"], vars={"ret": 5}, check="odd: 1·1·5 = 5", en="5^1", hi="5^1", title="return"),
     rec(["p(5,3)"], vars={"ret": 125}, check="odd: 5·5·5 = 125", en="5^3", hi="5^3", title="return"),
     rec(["p(4,2)", "p(4,1)"], vars={"ret": 4}, check="p(4,1) = 4", en="Now 4^2.", hi="Ab 4^2.", title="4^2"),
     rec(["p(4,2)"], vars={"ret": 16}, check="even: 4·4 = 16", en="4^2", hi="4^2", title="return"),
     step(vars={"answer": 2000}, final=True, check="125 · 16 % MOD = 2000", en="Same answer in O(log n).", hi="Same answer O(log n) me.")]
DRY = {"brute": {"input": "n = 5", "steps": b}, "optimal": {"input": "n = 5", "steps": o}}
