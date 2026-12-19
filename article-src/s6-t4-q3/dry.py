from dryhelp import step, ll
d = lambda v, **k: ll(v, link="d", **k)
A = [1, 1, 1, 2, 3]
o = [step(arrays=[d(A, ptr={"temp": 0, "nextNode": 1}, hl=[1])], check="1 == 1 → skip", en="Skip equal values.", hi="Equal values skip.", title="skip"),
     step(arrays=[d(A, ptr={"temp": 0, "nextNode": 3}, dim=[1, 2])], check="nextNode stops at 2", en="End of the run.", hi="Run khatam.", title="run end"),
     step(arrays=[d([1, 2, 3], ptr={"temp": 0, "nextNode": 1})], check="1.next = 2; 2.prev = 1", en="Link both ways.", hi="Dono taraf link.", title="link"),
     step(arrays=[d([1, 2, 3], ptr={"temp": 1, "nextNode": 2})], check="2 ≠ 3 → nothing to skip", en="Next value differs.", hi="Agli value alag.", title="temp = 2"),
     step(arrays=[d([1, 2, 3])], final=True, check="temp = 3, temp.next = null → stop", en="1 ⇄ 2 ⇄ 3", hi="1 ⇄ 2 ⇄ 3")]
DRY = {"optimal": {"input": "1 ⇄ 1 ⇄ 1 ⇄ 2 ⇄ 3", "steps": o}}
