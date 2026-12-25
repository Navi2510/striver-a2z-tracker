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

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

t = RT("power(x, n) calls; label = return value")
X = 2
def pw(n):
    t.call(f"n{n}")
    if n == 0:
        t.snap(f"power(2, 0): n == 0 → return 1", en="Base case x⁰ = 1.", hi="Base case x⁰ = 1.", title="base", vars={"x": X, "n": n})
        t.ret("ret 1"); return 1
    t.snap(f"power(2, {n}): need half = power(2, {n} / 2 = {n // 2})", en="Go down with n / 2.", hi="n / 2 ke saath neeche.", title=f"call n={n}", vars={"x": X, "n": n, "n / 2": n // 2})
    half = pw(n // 2)
    r = half * half * (X if n % 2 else 1)
    t.snap(f"back in power(2, {n}): half = {half}; n {'odd' if n % 2 else 'even'} → " + (f"{half}·{half}·2 = {r}" if n % 2 else f"{half}·{half} = {r}"), en="Square the half (one extra x if n is odd).", hi="Half ka square (n odd ho to ek extra x).", title=f"return {r}", vars={"x": X, "n": n, "half": half, "return": r})
    t.ret(f"ret {r}"); return r
r = pw(10)
t.snap("power(2, 10) = 1024 after only 5 calls", en="log₂(10) + 1 calls instead of 10 multiplications.", hi="10 multiplications ki jagah log₂(10) + 1 calls.", final=True, vars={"answer": r}, cur=None)
DRY["optimal"] = {"input": "x = 2, n = 10", "steps": t.steps()}
