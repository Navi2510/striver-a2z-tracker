from dryhelp import step, arr, rec
b = [step(arrays=[arr([1, 2, 3], "stack (bottom→top)"), arr([3, 2, 1], "vals (pop order)")], check="pop all", en="Top comes out first.", hi="Top pehle nikalta.", title="pop"),
     step(arrays=[arr([3, 2, 1], "stack (bottom→top)", ok=[0, 1, 2])], final=True, check="push 3, 2, 1", en="Old top 3 is at the bottom.", hi="Purana top 3 bottom pe.")]
o = [rec(["rev([1,2,3])"], extra=[arr([1, 2], "stack")], check="pop 3", en="Hold 3.", hi="3 hold.", title="pop 3"),
     rec(["rev([1,2,3])", "rev([1,2])"], extra=[arr([1], "stack")], check="pop 2", en="Hold 2.", hi="2 hold.", title="pop 2"),
     rec(["rev([1,2,3])", "rev([1,2])", "rev([1])"], extra=[arr(["∅"], "stack")], check="pop 1 → empty → insertAtBottom(1)", en="Base, then 1 back.", hi="Base, phir 1 wapas.", title="pop 1"),
     rec(["rev([1,2,3])", "bottom(2)"], extra=[arr([1], "stack")], check="hold 1, push 2 into empty, push 1 back", en="2 goes under 1.", hi="2, 1 ke neeche.", title="insert 2"),
     rec(["rev([1,2,3])"], extra=[arr([2, 1], "stack", ok=[0, 1])], check="[1,2] reversed", en="Rest reversed.", hi="Baaki reverse.", title="after 2"),
     rec(["bottom(3)"], extra=[arr([2, 1], "stack")], check="hold 1, hold 2, push 3, push 2, push 1", en="3 goes to the very bottom.", hi="3 sabse neeche.", title="insert 3"),
     rec([], extra=[arr([3, 2, 1], "stack", ok=[0, 1, 2])], final=True, en="bottom → top: 3, 2, 1", hi="bottom → top: 3, 2, 1")]
DRY = {"brute": {"input": "bottom → top: [1, 2, 3]", "steps": b}, "optimal": {"input": "bottom → top: [1, 2, 3]", "steps": o}}
