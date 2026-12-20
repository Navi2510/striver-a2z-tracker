from dryhelp import step
o = []; x = 3; n = 13; ans = 1; k = 0
while n:
    bit = n & 1
    if bit: ans *= x
    o.append(step(vars={"bit": bit, "x = 3^(2^k)": x, "ans": ans}, changed=["ans"] if bit else None, check=(f"bit {k} = 1 → ans ·= {x}" if bit else f"bit {k} = 0 → skip") + f"; x → {x * x}", en="Use the bit, then square.", hi="Bit use, phir square.", title=f"bit {k}"))
    x *= x; n >>= 1; k += 1
o.append(step(vars={"answer": ans}, final=True, check="3^13 = 3^8 · 3^4 · 3^1", en="4 iterations for n = 13.", hi="n = 13 pe 4 iterations."))
b = [step(vars={"i": 13, "ans": 3 ** 13}, final=True, check="13 multiplications", en="One multiply per unit of n.", hi="n ki har unit ek multiply.")]
DRY = {"brute": {"input": "x = 3, n = 13", "steps": b}, "optimal": {"input": "x = 3, n = 13", "steps": o}}
