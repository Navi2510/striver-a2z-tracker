from dryhelp import step, arr, rec
b = [step(arrays=[arr([3, 1, 2], "stack (bottom→top)"), arr([2, 1, 3], "vals")], check="pop all", en="Empty into a list.", hi="List me nikalo.", title="pop"),
     step(arrays=[arr([1, 2, 3], "vals", ok=[0, 1, 2])], check="sort ascending", en="Sort.", hi="Sort.", title="sort"),
     step(arrays=[arr([1, 2, 3], "stack (bottom→top)", ok=[2])], final=True, check="push 1, 2, 3", en="3 on top.", hi="3 top pe.")]
o = [rec(["sort([3,1,2])"], extra=[arr([3, 1], "stack")], check="pop 2, sort the rest", en="Hold 2.", hi="2 hold.", title="pop 2"),
     rec(["sort([3,1,2])", "sort([3,1])"], extra=[arr([3], "stack")], check="pop 1, sort the rest", en="Hold 1.", hi="1 hold.", title="pop 1"),
     rec(["sort([3,1,2])", "sort([3,1])", "sort([3])"], extra=[arr(["∅"], "stack")], check="pop 3; empty → insert 3", en="Base case, then insert 3.", hi="Base case, phir 3 insert.", title="pop 3"),
     rec(["sort([3,1,2])", "sort([3,1])", "ins(1)"], extra=[arr(["∅"], "stack")], check="top 3 > 1 → hold 3, insert 1 into empty", en="3 is bigger than 1.", hi="3, 1 se bada.", title="insert 1"),
     rec(["sort([3,1,2])"], extra=[arr([1, 3], "stack", ok=[0, 1])], check="push 1, then push 3 back", en="[1, 3] sorted.", hi="[1, 3] sorted.", title="after 1"),
     rec(["sort([3,1,2])", "ins(2)"], extra=[arr([1], "stack")], check="top 3 > 2 → hold 3; top 1 ≤ 2 → push 2", en="Dig until top ≤ 2.", hi="top ≤ 2 tak khodo.", title="insert 2"),
     rec([], extra=[arr([1, 2, 3], "stack", ok=[0, 1, 2])], final=True, check="push 3 back", en="Sorted, 3 on top.", hi="Sorted, 3 top pe.")]
DRY = {"brute": {"input": "bottom → top: [3, 1, 2]", "steps": b}, "optimal": {"input": "bottom → top: [3, 1, 2]", "steps": o}}
