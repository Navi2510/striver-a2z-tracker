from dryhelp import step, arr
o = [step(arrays=[arr(["2", "1"], "freq 1 (recent → old)")], vars={"minFreq": 1}, check="put(1,1), put(2,2)", en="Both at freq 1.", hi="Dono freq 1.", title="puts"),
     step(arrays=[arr(["2"], "freq 1"), arr(["1"], "freq 2", ok=[0])], vars={"get(1)": 1, "minFreq": 1}, check="get(1) → 1 moves to freq 2", en="Touch.", hi="Touch.", title="get 1"),
     step(arrays=[arr(["3"], "freq 1", ok=[0]), arr(["1"], "freq 2")], vars={"minFreq": 1}, check="put(3): full → evict tail of freq 1 = key 2", en="2 evicted.", hi="2 evict.", title="put 3"),
     step(arrays=[arr(["∅"], "freq 1"), arr(["3", "1"], "freq 2", ok=[0])], vars={"get(2)": -1, "get(3)": 3, "minFreq": 2}, changed=["minFreq"], check="get(3): freq-1 list empties → minFreq = 2", en="minFreq moves up.", hi="minFreq upar.", title="get 3"),
     step(arrays=[arr(["4"], "freq 1", ok=[0]), arr(["3"], "freq 2")], vars={"minFreq": 1}, changed=["minFreq"], check="put(4): evict tail of freq 2 = key 1 (older); new key → minFreq 1", en="LRU tie-break.", hi="LRU tie-break.", title="put 4"),
     step(vars={"get(1)": -1, "get(3)": 3, "get(4)": 4}, final=True, en="Outputs 1, -1, 3, -1, 3, 4.", hi="Outputs 1, -1, 3, -1, 3, 4.")]
DRY = {"optimal": {"input": "capacity 2 sequence", "steps": o}}
