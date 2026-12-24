from dryhelp import step, arr
A = [10, 20, 30, 25, 15]
b = [step(arrays=[arr(A, "arr", hl=[0], ok=[1, 2, 3, 4])], check="root 10: whole tree ≥ 10 ✓", en="Check 10 against everything below it.", hi="10 ko neeche sab se check.", title="i = 0"),
     step(arrays=[arr(A, "arr", hl=[1], ok=[3], dim=[0, 2])], check="i = 1 (20): subtree 25 ✓, 15 < 20 ✗", en="15 is below 20 but smaller.", hi="15, 20 ke neeche par chhota.", title="i = 1"),
     step(vars={"answer": "false"}, final=True, en="Not a min-heap.", hi="Min-heap nahi.")]
o = [step(arrays=[arr(A, "arr", hl=[0], ok=[1, 2])], vars={"i": 0, "l": 1, "r": 2}, check="10 ≤ 20 ✓, 10 ≤ 30 ✓", en="Parent 0 is fine.", hi="Parent 0 theek.", title="i = 0"),
     step(arrays=[arr(A, "arr", hl=[1], ok=[3], dim=[0, 2])], vars={"i": 1, "l": 3, "r": 4}, check="20 ≤ 25 ✓, 20 > 15 ✗", en="Right child is smaller → false.", hi="Right child chhota → false.", title="i = 1"),
     step(vars={"answer": "false"}, final=True, en="Last parent was (5 − 2)/2 = 1.", hi="Last parent (5 − 2)/2 = 1 tha.")]
DRY = {"brute": {"input": "arr = [10, 20, 30, 25, 15]", "steps": b}, "optimal": {"input": "arr = [10, 20, 30, 25, 15]", "steps": o}}
