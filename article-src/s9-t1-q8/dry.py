from dryhelp import step, arr
b = [step(arrays=[arr(["(−2,−2)"], "stack")], check="push −2", en="First: min = itself.", hi="Pehla: min = khud.", title="push −2"),
     step(arrays=[arr(["(−2,−2)", "(0,−2)"], "stack")], check="push 0 → min(0, −2) = −2", en="Carry the min.", hi="Min carry.", title="push 0"),
     step(arrays=[arr(["(−2,−2)", "(0,−2)", "(−3,−3)"], "stack", ok=[2])], vars={"getMin": -3}, check="push −3 → new min", en="getMin = −3.", hi="getMin = −3.", title="push −3"),
     step(arrays=[arr(["(−2,−2)", "(0,−2)"], "stack")], vars={"top": 0, "getMin": -2}, final=True, check="pop → previous min is back", en="O(1) restore.", hi="O(1) restore.")]
o = [step(arrays=[arr([-2], "stack")], vars={"mini": -2}, check="push −2 (first)", en="mini = −2.", hi="mini = −2.", title="push −2"),
     step(arrays=[arr([-2, 0], "stack")], vars={"mini": -2}, check="0 ≥ −2 → normal push", en="Stored as is.", hi="Waise hi store.", title="push 0"),
     step(arrays=[arr([-2, 0, -4], "stack", hl=[2])], vars={"mini": -3}, changed=["mini"], check="−3 < −2 → push 2(−3) − (−2) = −4", en="Encoded.", hi="Encoded.", title="push −3"),
     step(vars={"top()": -3, "getMin()": -3}, check="top −4 < mini → real value is mini = −3", en="Decode on top.", hi="Top pe decode.", title="top"),
     step(arrays=[arr([-2, 0], "stack")], vars={"mini": -2}, changed=["mini"], check="pop −4 < −3 → mini = 2(−3) − (−4) = −2", en="Old min restored.", hi="Purana min wapas.", title="pop"),
     step(vars={"top()": 0, "getMin()": -2}, final=True, en="One number per element.", hi="Har element ek number.")]
DRY = {"brute": {"input": "push −2, 0, −3, getMin, pop, top, getMin", "steps": b}, "optimal": {"input": "push −2, 0, −3, getMin, pop, top, getMin", "steps": o}}
