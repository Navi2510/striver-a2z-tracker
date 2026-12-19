from dryhelp import step, ll, arr, rec
b = [step(arrays=[ll([4, 2, 1, 3]), arr([4, 2, 1, 3], "vals")], check="copy values", en="Copy.", hi="Copy.", title="copy"),
     step(arrays=[arr([1, 2, 3, 4], "vals", ok=[0, 1, 2, 3])], check="sort(vals)", en="Sort the array.", hi="Array sort.", title="sort"),
     step(arrays=[ll([1, 2, 3, 4], ok=[0, 1, 2, 3])], check="write back", en="Overwrite nodes.", hi="Nodes overwrite.", title="write"),
     step(arrays=[ll([1, 2, 3, 4])], final=True, en="1 → 2 → 3 → 4", hi="1 → 2 → 3 → 4")]
o = [step(arrays=[ll([4, 2, 1, 3], ptr={"mid": 1})], check="first middle = 2 → split after it", en="Split into 4 → 2 and 1 → 3.", hi="4 → 2 aur 1 → 3 me split.", title="split"),
     step(arrays=[ll([4, 2], name="left"), ll([1, 3], name="right")], check="mid.next = null", en="Two independent lists.", hi="Do alag lists.", title="cut"),
     step(arrays=[ll([4], name="L.left"), ll([2], name="L.right"), ll([1], name="R.left"), ll([3], name="R.right")], check="split again until single nodes", en="Base case: 1 node is sorted.", hi="Base case: 1 node sorted.", title="split ×2"),
     step(arrays=[ll([2, 4], name="left", ok=[0, 1]), ll([1, 3], name="right", ok=[0, 1])], check="merge(4, 2) = 2 → 4; merge(1, 3) = 1 → 3", en="Merge the pairs.", hi="Pairs merge.", title="merge level 1"),
     step(arrays=[ll([2, 4], name="a", ptr={"a": 0}), ll([1, 3], name="b", ptr={"b": 0}), ll([1], name="merged", ok=[0])], check="1 < 2 → take 1", en="Take the smaller head.", hi="Chhota head lo.", title="merge"),
     step(arrays=[ll([2, 4], name="a", ptr={"a": 0}), ll([3], name="b", ptr={"b": 0}), ll([1, 2], name="merged", ok=[1])], check="2 < 3 → take 2", en="Take 2.", hi="2 lo.", title="merge"),
     step(arrays=[ll([4], name="a", ptr={"a": 0}), ll([3], name="b", ptr={"b": 0}), ll([1, 2, 3], name="merged", ok=[2])], check="3 < 4 → take 3; b empty", en="Take 3.", hi="3 lo.", title="merge"),
     step(arrays=[ll([1, 2, 3, 4], name="merged", ok=[3])], check="attach leftover 4", en="Leftover attached.", hi="Bacha hua attach.", title="leftover"),
     step(arrays=[ll([1, 2, 3, 4])], final=True, en="1 → 2 → 3 → 4", hi="1 → 2 → 3 → 4")]
DRY = {"brute": {"input": "4 → 2 → 1 → 3", "steps": b}, "optimal": {"input": "4 → 2 → 1 → 3", "steps": o}}
