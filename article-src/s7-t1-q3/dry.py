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

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

MOD = 10**9 + 7
t = RT("two fast-power trees: 5^even (left) and 4^odd (right)")
def pw(x, n):
    t.call(f"{x}^{n}")
    if n == 0:
        t.snap(f"power({x}, 0) → 1", en="Base case.", hi="Base case.", title="base", vars={"x": x, "n": 0})
        t.ret("ret 1"); return 1
    t.snap(f"power({x}, {n}): call power({x}, {n // 2})", en="Halve n.", hi="n aadha.", title=f"{x}^{n}", vars={"x": x, "n": n})
    half = pw(x, n // 2)
    r = half * half % MOD
    if n % 2: r = r * x % MOD
    t.snap(f"back in power({x}, {n}): half = {half} → {half}·{half}" + (f"·{x}" if n % 2 else "") + f" = {r}", en="Square (×x if odd).", hi="Square (odd ho to ×x).", title=f"= {r}", vars={"x": x, "n": n, "half": half, "return": r})
    t.ret(f"ret {r}"); return r
t.snap("n = 5 → even indices (0,2,4) = 3, odd indices (1,3) = 2 → answer = 5³ · 4²", en="Split into two powers.", hi="Do powers me baanto.", title="setup", vars={"n": 5, "even": 3, "odd": 2}, cur=None)
a = pw(5, 3); b = pw(4, 2)
t.snap(f"5³ · 4² = {a} · {b} = {a * b % MOD}", en="Multiply the two results.", hi="Dono results multiply.", final=True, vars={"answer": a * b % MOD}, cur=None)
DRY["optimal"] = {"input": "n = 5", "steps": t.steps()}
