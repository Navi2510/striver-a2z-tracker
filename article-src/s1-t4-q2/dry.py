from dryhelp import step
x = 4523; s = []
s.append(step(list("4523"), name="x", vars={"neg": "false"}, en="x is positive.", hi="x positive hai.", title="sign"))
s.append(step(list("3254"), name="rev", hl=[0, 1, 2, 3], check='reverse("4523") = "3254"', en="Reverse the string.", hi="String ulti karo.", title="reverse"))
s.append(step(list("3254"), name="rev", ok=[0, 1, 2, 3], vars={"answer": 3254}, changed=["answer"], check="3254 within int range ✅", final=True, en="Parse as long, in range → 3254.", hi="Long me parse, range me hai → 3254."))
o = []; rev = 0
while x:
    d = x % 10; old = rev; x //= 10; rev = rev * 10 + d
    o.append(step(list(str(x)) if x else ["0"], name="x", vars={"digit": d, "rev": rev}, changed=["digit", "rev"], check=f"{old} <= 214748364 ✅ → rev = {old}*10 + {d}", en=f"Pop {d}, push it: rev = {rev}.", hi=f"{d} nikalo, jodo: rev = {rev}.", title=f"digit {d}"))
o.append(step(list(str(rev)), name="rev", ok=[0, 1, 2, 3], vars={"answer": rev}, changed=["answer"], check="x == 0 → stop", final=True, en="Return 3254.", hi="3254 return karo."))
DRY = {"brute": {"input": "x = 4523", "steps": s}, "optimal": {"input": "x = 4523", "steps": o}}
