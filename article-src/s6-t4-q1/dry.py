from dryhelp import step, ll
d = lambda v, **k: ll(v, link="d", **k)
o = [step(arrays=[d([2, 5, 2, 7], ptr={"head,temp": 0}, hl=[0])], check="2 == key, temp is head → head = 5", en="Delete the head.", hi="Head delete.", title="node 0"),
     step(arrays=[d([5, 2, 7], ptr={"head,temp": 0})], check="5 ≠ 2 → keep", en="Move on.", hi="Aage.", title="node 1"),
     step(arrays=[d([5, 2, 7], ptr={"head": 0, "temp": 1}, hl=[1])], check="2 == key → 5.next = 7; 7.prev = 5", en="Unlink the middle 2.", hi="Middle 2 unlink.", title="node 2"),
     step(arrays=[d([5, 7], ptr={"head": 0, "temp": 1})], check="7 ≠ 2 → keep; next null → stop", en="Done.", hi="Done.", title="node 3"),
     step(arrays=[d([5, 7])], final=True, en="5 ⇄ 7", hi="5 ⇄ 7")]
DRY = {"optimal": {"input": "2 ⇄ 5 ⇄ 2 ⇄ 7, key = 2", "steps": o}}
