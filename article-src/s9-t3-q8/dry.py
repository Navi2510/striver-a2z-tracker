from dryhelp import step, arr
b = [step(vars={"[1]": 0, "[1,2]": 1, "[1,2,3]": 2}, check="start 0", en="Ranges.", hi="Ranges.", title="i = 0"),
     step(vars={"[2]": 0, "[2,3]": 1, "[3]": 0}, check="starts 1, 2", en="Ranges.", hi="Ranges.", title="i = 1, 2"),
     step(vars={"answer": 4}, final=True, en="0+1+2+0+1+0 = 4", hi="0+1+2+0+1+0 = 4")]
o = [step(arrays=[arr([1, 2, 3], "a"), arr([1, 2, 3], "#subarrays where max")], vars={"Σmax": 14}, check="1·1 + 2·2 + 3·3", en="Max contributions.", hi="Max contributions.", title="Σmax"),
     step(arrays=[arr([1, 2, 3], "a"), arr([3, 2, 1], "#subarrays where min")], vars={"Σmin": 10}, check="1·3 + 2·2 + 3·1", en="Min contributions.", hi="Min contributions.", title="Σmin"),
     step(vars={"answer": 4}, final=True, check="14 − 10", en="O(n).", hi="O(n).")]
DRY = {"brute": {"input": "[1, 2, 3]", "steps": b}, "optimal": {"input": "[1, 2, 3]", "steps": o}}
