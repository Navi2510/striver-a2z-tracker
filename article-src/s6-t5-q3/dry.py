from dryhelp import step, ll, arr, rec
b = [step(arrays=[ll([5, 8], name="col 1"), ll([2, 9], name="col 2"), ll([4, 6], name="col 3"), arr([5, 8, 2, 9, 4, 6], "vals")], check="collect all values", en="Gather.", hi="Collect.", title="collect"),
     step(arrays=[arr([2, 4, 5, 6, 8, 9], "vals", ok=list(range(6)))], check="sort", en="Sort.", hi="Sort.", title="sort"),
     step(arrays=[ll([2, 4, 5, 6, 8, 9], name="child list", ok=list(range(6)))], check="build with child links", en="Rebuild vertically.", hi="Vertical rebuild.", title="build"),
     step(arrays=[ll([2, 4, 5, 6, 8, 9], name="child list")], final=True, en="2 → 4 → 5 → 6 → 8 → 9", hi="2 → 4 → 5 → 6 → 8 → 9")]
o = [rec(["flat(5)", "flat(2)", "flat(4)"], extra=[ll([4, 6], name="col 3")], check="4.next == null → return column 4 → 6", en="Rightmost column is already flat.", hi="Sabse right column already flat.", title="base"),
     rec(["flat(5)", "flat(2)"], extra=[ll([2, 9], name="col 2"), ll([4, 6], name="rest"), ll([2, 4, 6, 9], name="merged", ok=[0, 1, 2, 3])], check="merge(2 → 9, 4 → 6)", en="Merge column 2 into the rest.", hi="Column 2 ko rest me merge.", title="merge col 2"),
     rec(["flat(5)"], extra=[ll([5, 8], name="col 1"), ll([2, 4, 6, 9], name="rest"), ll([2, 4, 5, 6, 8, 9], name="merged", ok=list(range(6)))], check="merge(5 → 8, 2 → 4 → 6 → 9)", en="Merge column 1.", hi="Column 1 merge.", title="merge col 1"),
     rec([], extra=[ll([2, 4, 5, 6, 8, 9], name="child list")], final=True, en="2 → 4 → 5 → 6 → 8 → 9 (child only)", hi="2 → 4 → 5 → 6 → 8 → 9 (sirf child)")]
DRY = {"brute": {"input": "columns 5→8 | 2→9 | 4→6", "steps": b}, "optimal": {"input": "columns 5→8 | 2→9 | 4→6", "steps": o}}
