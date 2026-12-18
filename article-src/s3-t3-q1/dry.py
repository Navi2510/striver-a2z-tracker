from dryhelp import step, arr
import math
s = []
for col in range(1, 6):
    s.append(step(arrays=[arr([math.comb(4, c) for c in range(col)], "row 5", hl=[col-1])], check=f"nCr(4, {col-1}) = {math.comb(4, col-1)}", en=f"Column {col}: 4C{col-1}.", hi=f"Column {col}: 4C{col-1}.", title=f"col = {col}"))
s.append(step(arrays=[arr([1, 4, 6, 4, 1], "row 5", ok=[0, 1, 2, 3, 4])], final=True, en="Row 5 done (rows 1–4 are built the same way).", hi="Row 5 ho gayi (rows 1–4 bhi aise hi)."))
o = [step(arrays=[arr([1], "row 5", hl=[0])], vars={"ans": 1}, en="Every row starts with 1.", hi="Har row 1 se shuru.", title="start")]; a = 1; r = [1]
for col in range(1, 5):
    old = a; a = a * (5 - col) // col; r.append(a)
    o.append(step(arrays=[arr(r, "row 5", hl=[col])], vars={"ans": a}, changed=["ans"], check=f"{old} × (5 − {col}) / {col} = {a}", en=f"Next element {a}.", hi=f"Agla element {a}.", title=f"col = {col}"))
o.append(step(arrays=[arr(r, "row 5", ok=[0, 1, 2, 3, 4])], final=True, en="Row 5 = 1 4 6 4 1.", hi="Row 5 = 1 4 6 4 1."))
DRY = {"brute": {"input": "numRows = 5 (showing row 5)", "steps": s}, "optimal": {"input": "numRows = 5 (showing row 5)", "steps": o}}
