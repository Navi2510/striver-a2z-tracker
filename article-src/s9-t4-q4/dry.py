from dryhelp import step, ll
d = lambda v, **k: ll(v, name="recency (head → tail)", link="d", **k)
o = [step(arrays=[d(["1:1"])], check="put(1,1)", en="Insert at front.", hi="Front pe insert.", title="put 1"),
     step(arrays=[d(["2:2", "1:1"], ok=[0])], check="put(2,2)", en="2 is most recent.", hi="2 sabse recent.", title="put 2"),
     step(arrays=[d(["1:1", "2:2"], ok=[0])], vars={"get(1)": 1}, check="get(1) → move 1 to front", en="1 becomes recent.", hi="1 recent bana.", title="get 1"),
     step(arrays=[d(["3:3", "1:1"], ok=[0])], check="put(3,3): full → evict tail.prev = 2", en="2 evicted.", hi="2 evict.", title="put 3"),
     step(arrays=[d(["3:3", "1:1"])], vars={"get(2)": -1}, check="2 not in map", en="Miss.", hi="Miss.", title="get 2"),
     step(arrays=[d(["4:4", "3:3"], ok=[0])], check="put(4,4): evict 1", en="1 evicted.", hi="1 evict.", title="put 4"),
     step(vars={"get(1)": -1, "get(3)": 3, "get(4)": 4}, final=True, en="Outputs 1, -1, -1, 3, 4.", hi="Outputs 1, -1, -1, 3, 4.")]
DRY = {"brute": {"input": "capacity 2 sequence", "steps": o}, "optimal": {"input": "capacity 2 sequence", "steps": o}}
