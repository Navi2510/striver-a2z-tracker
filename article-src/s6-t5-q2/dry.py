from dryhelp import step, ll
b = [step(arrays=[ll([1, 2, 3, 4, 5], ptr={"temp": 3}, dim=[4])], vars={"n": 5, "k": 2}, check="k % 5 = 2; temp = second-last (4)", en="Rotation 1: detach 5.", hi="Rotation 1: 5 alag.", title="rot 1"),
     step(arrays=[ll([5, 1, 2, 3, 4], ptr={"head": 0}, ok=[0])], check="5.next = head; head = 5", en="5 moves to the front.", hi="5 front pe.", title="rot 1 done"),
     step(arrays=[ll([5, 1, 2, 3, 4], ptr={"temp": 3}, dim=[4])], check="temp = second-last (3); last = 4", en="Rotation 2: detach 4.", hi="Rotation 2: 4 alag.", title="rot 2"),
     step(arrays=[ll([4, 5, 1, 2, 3], ptr={"head": 0}, ok=[0])], check="4.next = head; head = 4", en="4 moves to the front.", hi="4 front pe.", title="rot 2 done"),
     step(arrays=[ll([4, 5, 1, 2, 3])], final=True, en="4 → 5 → 1 → 2 → 3", hi="4 → 5 → 1 → 2 → 3")]
o = [step(arrays=[ll([1, 2, 3, 4, 5], ptr={"tail": 4})], vars={"len": 5, "k": 2}, check="len = 5, k % 5 = 2", en="Length and tail.", hi="Length aur tail.", title="measure"),
     step(arrays=[ll([1, 2, 3, 4, 5], ptr={"head": 0, "tail": 4}, cycle=0)], check="tail.next = head", en="Make a circle.", hi="Circle banao.", title="circle"),
     step(arrays=[ll([1, 2, 3, 4, 5], ptr={"newTail": 2}, cycle=0, ok=[2])], check="len − k = 3rd node → newTail = 3 (2 moves)", en="Find the new tail.", hi="Naya tail dhundho.", title="new tail"),
     step(arrays=[ll([4, 5, 1, 2, 3], ptr={"newHead": 0, "newTail": 4})], check="newHead = 4; newTail.next = null", en="Break the circle.", hi="Circle todo.", title="cut"),
     step(arrays=[ll([4, 5, 1, 2, 3])], final=True, en="4 → 5 → 1 → 2 → 3", hi="4 → 5 → 1 → 2 → 3")]
DRY = {"brute": {"input": "1 → 2 → 3 → 4 → 5, k = 2", "steps": b}, "optimal": {"input": "1 → 2 → 3 → 4 → 5, k = 2", "steps": o}}
