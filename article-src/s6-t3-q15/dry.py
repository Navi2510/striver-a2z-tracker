from dryhelp import step, ll
o = [step(arrays=[ll([2, 4, 3], name="l1", ptr={"l1": 0}), ll([5, 6, 4], name="l2", ptr={"l2": 0}), ll([7], name="result", ok=[0])], vars={"sum": 7, "carry": 0}, check="0 + 2 + 5 = 7 → digit 7, carry 0", en="Units column.", hi="Units column.", title="col 1"),
     step(arrays=[ll([2, 4, 3], name="l1", ptr={"l1": 1}), ll([5, 6, 4], name="l2", ptr={"l2": 1}), ll([7, 0], name="result", ok=[1])], vars={"sum": 10, "carry": 1}, changed=["sum", "carry"], check="0 + 4 + 6 = 10 → digit 0, carry 1", en="Tens column makes a carry.", hi="Tens column carry banata.", title="col 2"),
     step(arrays=[ll([2, 4, 3], name="l1", ptr={"l1": 2}), ll([5, 6, 4], name="l2", ptr={"l2": 2}), ll([7, 0, 8], name="result", ok=[2])], vars={"sum": 8, "carry": 0}, changed=["sum", "carry"], check="1 + 3 + 4 = 8 → digit 8, carry 0", en="Hundreds column.", hi="Hundreds column.", title="col 3"),
     step(arrays=[ll([7, 0, 8], name="result")], vars={"answer": "807"}, final=True, check="l1, l2 null and carry 0 → stop", en="7 → 0 → 8 = 807", hi="7 → 0 → 8 = 807")]
DRY = {"optimal": {"input": "l1 = 2 → 4 → 3, l2 = 5 → 6 → 4", "steps": o}}
