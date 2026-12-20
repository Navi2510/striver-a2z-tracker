from dryhelp import step, arr
o = [step(arrays=[arr([10], "stack")], check="10 → push", en="Right-mover.", hi="Right-mover.", title="10"),
     step(arrays=[arr([10, 2], "stack")], check="2 → push", en="Right-mover.", hi="Right-mover.", title="2"),
     step(arrays=[arr([10, 2], "stack", hl=[1])], check="−5 vs 2: 2 < 5 → pop 2", en="Collision.", hi="Collision.", title="-5 vs 2"),
     step(arrays=[arr([10], "stack", hl=[0])], check="−5 vs 10: 10 > 5 → −5 explodes", en="Left-mover dies.", hi="Left-mover khatam.", title="-5 vs 10"),
     step(arrays=[arr([10], "stack", ok=[0])], final=True, en="[10]", hi="[10]")]
DRY = {"optimal": {"input": "[10, 2, -5]", "steps": o}}
