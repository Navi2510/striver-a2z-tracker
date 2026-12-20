from dryhelp import step, arr
o = [step(arrays=[arr([1, 0, 1, 0, 0], "heights row 0")], vars={"best": 1}, check="largest = 1", en="Row 0.", hi="Row 0.", title="row 0"),
     step(arrays=[arr([2, 0, 2, 1, 1], "heights row 1")], vars={"best": 3}, changed=["best"], check="largest = 3 (1 × 3)", en="Row 1.", hi="Row 1.", title="row 1"),
     step(arrays=[arr([3, 1, 3, 2, 2], "heights row 2", ok=[2, 3, 4])], vars={"best": 6}, changed=["best"], check="largest = 6 (2 × 3)", en="Row 2.", hi="Row 2.", title="row 2"),
     step(arrays=[arr([4, 0, 0, 3, 0], "heights row 3")], vars={"best": 6}, check="largest = 4", en="Row 3.", hi="Row 3.", title="row 3"),
     step(vars={"answer": 6}, final=True, en="6.", hi="6.")]
DRY = {"optimal": {"input": "the 4 × 5 example", "steps": o}}
