from dryhelp import step, arr
o = [step(arrays=[arr([2, 1], "q (front→back)", ptr={"front": 0})], check="state after push 1, push 2", en="Newest (2) at the front.", hi="Sabse naya (2) front pe.", title="start"),
     step(arrays=[arr([2, 1, 3], "q", ok=[2])], check="push 3: add at the back", en="Wrong place for now.", hi="Abhi galat jagah.", title="add 3"),
     step(arrays=[arr([1, 3, 2], "q", hl=[2])], check="rotate 1: move 2 behind", en="size − 1 = 2 rotations.", hi="size − 1 = 2 rotations.", title="rotate 1"),
     step(arrays=[arr([3, 2, 1], "q", ptr={"front": 0}, ok=[0])], check="rotate 2: move 1 behind", en="3 is at the front.", hi="3 front pe.", title="rotate 2"),
     step(arrays=[arr([2, 1], "q", ptr={"front": 0})], vars={"pop()": 3}, final=True, check="pop → 3 (LIFO)", en="Stack behaviour.", hi="Stack behaviour.")]
DRY = {"brute": {"input": "push 1, push 2, push 3, pop", "steps": o}, "optimal": {"input": "push 1, push 2, push 3, pop", "steps": o}}
