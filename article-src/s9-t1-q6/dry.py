from dryhelp import step, ll
o = [step(arrays=[ll([2], ptr={"front,rear": 0})], check="push 2: first node", en="front = rear.", hi="front = rear.", title="push 2"),
     step(arrays=[ll([2, 3], ptr={"front": 0, "rear": 1}, ok=[1])], check="push 3: rear.next = 3", en="Attach at rear.", hi="rear pe jodo.", title="push 3"),
     step(arrays=[ll([2, 3, 4], ptr={"front": 0, "rear": 2}, ok=[2])], check="push 4", en="Attach at rear.", hi="rear pe jodo.", title="push 4"),
     step(arrays=[ll([3, 4], ptr={"front": 0, "rear": 1})], vars={"pop()": 2}, final=True, check="pop → front = front.next", en="FIFO.", hi="FIFO.")]
DRY = {"linkedList": {"input": "push 2, 3, 4, pop", "steps": o}}
