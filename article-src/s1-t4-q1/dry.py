from dryhelp import step
n = 7789; st = []; cnt = 0
while n > 0:
    d = n % 10; cnt += 1; nn = n // 10
    st.append(step([int(c) for c in str(n)], name="n", hl=[len(str(n))-1], vars={"n": nn, "cnt": cnt}, changed=["n", "cnt"], check=f"{n} > 0 ✅ → drop {d}", en=f"Remove last digit {d}: n = {nn}, cnt = {cnt}.", hi=f"Last digit {d} hatao: n = {nn}, cnt = {cnt}.", title=f"n = {n}"))
    n = nn
st.append(step(["0"], name="n", vars={"answer": cnt}, changed=["answer"], check="0 > 0 ❌ stop", final=True, en="n became 0. Return 4.", hi="n 0 ho gaya. 4 return karo."))
import math
s2 = [step([7, 7, 8, 9], name="n", vars={"log10(n)": "3.891"}, check="log10(7789) ≈ 3.891", en="Take log base 10.", hi="Base 10 ka log lo.", title="log10"),
      step([7, 7, 8, 9], name="n", ok=[0, 1, 2, 3], vars={"answer": 4}, changed=["answer"], check="floor(3.891) + 1 = 4", final=True, en="Floor and add 1 → 4.", hi="Floor karke 1 jodo → 4.")]
DRY = {"brute": {"input": "n = 7789", "steps": st}, "optimal": {"input": "n = 7789", "steps": s2}}
