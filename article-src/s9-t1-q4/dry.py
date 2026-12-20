from dryhelp import step, arr
o = [step(arrays=[arr([1, 2, 3], "in (bottom→top)"), arr(["∅"], "out")], check="push 1, 2, 3 → all go to in", en="Pushes are O(1).", hi="Pushes O(1).", title="push ×3"),
     step(arrays=[arr(["∅"], "in"), arr([3, 2, 1], "out (bottom→top)", ok=[2])], check="pop: out empty → pour in into out", en="Order reversed: 1 on top.", hi="Order reverse: 1 top pe.", title="pour"),
     step(arrays=[arr(["∅"], "in"), arr([3, 2], "out")], vars={"pop()": 1}, check="out.pop() → 1", en="Oldest out.", hi="Sabse purana bahar.", title="pop"),
     step(arrays=[arr([4], "in"), arr([3, 2], "out")], check="push 4 → in (out not touched)", en="New elements wait in in.", hi="Naye elements in me wait.", title="push 4"),
     step(arrays=[arr([4], "in"), arr([3], "out")], vars={"pop()": 2}, final=True, check="out not empty → no pour; pop → 2", en="Still FIFO.", hi="Abhi bhi FIFO.")]
DRY = {"brute": {"input": "push 1,2,3, pop, push 4, pop", "steps": o}, "optimal": {"input": "push 1,2,3, pop, push 4, pop", "steps": o}}
