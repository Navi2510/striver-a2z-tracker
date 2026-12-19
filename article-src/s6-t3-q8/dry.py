from dryhelp import step, ll, arr
A = [1, 2, 3, 4, 5]
b = [step(arrays=[ll(A, ok=[0, 2, 4]), arr([1, 3, 5], "vals")], check="odd positions → 1, 3, 5", en="Collect odd positions.", hi="Odd positions collect karo.", title="odds"),
     step(arrays=[ll(A, ok=[1, 3]), arr([1, 3, 5, 2, 4], "vals")], check="even positions → 2, 4", en="Then even positions.", hi="Phir even positions.", title="evens"),
     step(arrays=[ll([1, 3, 5, 2, 4], ok=list(range(5)))], check="write vals back in order", en="Overwrite nodes.", hi="Nodes overwrite karo.", title="write"),
     step(arrays=[ll([1, 3, 5, 2, 4])], final=True, en="1 → 3 → 5 → 2 → 4", hi="1 → 3 → 5 → 2 → 4")]
o = [step(arrays=[ll([1], name="odd chain", ptr={"odd": 0}), ll([2], name="even chain", ptr={"even,evenHead": 0}), ll([3, 4, 5], name="rest")], check="odd = 1, even = 2, evenHead = 2", en="Start the two chains.", hi="Do chains start karo.", title="start"),
     step(arrays=[ll([1, 3], name="odd chain", ptr={"odd": 1}), ll([2, 4], name="even chain", ptr={"evenHead": 0, "even": 1}), ll([5], name="rest")], check="1.next = 3; 2.next = 4; move", en="Link to next odd / even.", hi="Agle odd / even se link.", title="iter 1"),
     step(arrays=[ll([1, 3, 5], name="odd chain", ptr={"odd": 2}), ll([2, 4], name="even chain", ptr={"evenHead": 0, "even": 1}, end="null")], check="3.next = 5; 4.next = null; even = null → stop", en="Even ran out.", hi="Even khatam.", title="iter 2"),
     step(arrays=[ll([1, 3, 5, 2, 4], ptr={"odd": 2, "evenHead": 3}, ok=[3])], check="odd.next = evenHead (5 → 2)", en="Join the chains.", hi="Chains jodo.", title="join"),
     step(arrays=[ll([1, 3, 5, 2, 4])], final=True, en="1 → 3 → 5 → 2 → 4", hi="1 → 3 → 5 → 2 → 4")]
DRY = {"brute": {"input": "1 → 2 → 3 → 4 → 5", "steps": b}, "optimal": {"input": "1 → 2 → 3 → 4 → 5", "steps": o}}
