from dryhelp import step, arr
A = [1, 1, 2, 1, 1]
o = [step(arrays=[arr(A, "nums"), arr([1, 1, 0, 1, 1], "x % 2")], check="odd → 1, even → 0", en="Turn it into a binary array.", hi="Binary array banao.", title="map"),
     step(vars={"atMost(3)": 14}, check="windows with ≤ 3 odds", en="Pass 1.", hi="Pass 1.", title="atMost(3)"),
     step(vars={"atMost(2)": 12}, check="windows with ≤ 2 odds", en="Pass 2.", hi="Pass 2.", title="atMost(2)"),
     step(vars={"answer": 2}, final=True, check="14 − 12 = 2", en="Exactly 3 odds.", hi="Exactly 3 odds.")]
b = [step(arrays=[arr(A, "nums", ok=[0, 1, 2, 3])], check="i = 0: [1,1,2,1] has 3 odds → +1", en="Start 0.", hi="Start 0.", title="i = 0"), step(arrays=[arr(A, "nums", ok=[1, 2, 3, 4])], check="i = 1: [1,2,1,1] → +1", en="Start 1.", hi="Start 1.", title="i = 1"), step(vars={"answer": 2}, final=True, en="2.", hi="2.")]
DRY = {"brute": {"input": "[1,1,2,1,1], k = 3", "steps": b}, "optimal": {"input": "[1,1,2,1,1], k = 3", "steps": o}}
