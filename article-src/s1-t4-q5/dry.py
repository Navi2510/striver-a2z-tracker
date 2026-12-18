from dryhelp import step
n = 371; k = 3; s = [step(list("371"), name="n", vars={"k": 3, "sum": 0}, check="k = digits(371) = 3", en="Power to use is 3.", hi="Power 3 lagegi.", title="count digits")]
dup = n; tot = 0
while dup:
    d = dup % 10; tot += d ** k; dup //= 10
    s.append(step(list(str(dup)) if dup else ["0"], name="dup", vars={"d": d, "sum": tot}, changed=["d", "sum"], check=f"sum += {d}^3 = {d**3}", en=f"Digit {d} adds {d**3} → sum {tot}.", hi=f"Digit {d} se {d**3} juda → sum {tot}.", title=f"digit {d}"))
s.append(step(list("371"), name="n", ok=[0, 1, 2], vars={"answer": "true"}, changed=["answer"], check="sum 371 == n 371 ✅", final=True, en="Equal → Armstrong.", hi="Barabar → Armstrong."))
DRY = {"optimal": {"input": "n = 371", "steps": s}}
