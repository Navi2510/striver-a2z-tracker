from dryhelp import step, arr
o = [step(arrays=[arr(["_", "_", "_"], "arr")], vars={"top": -1}, check="empty", en="Start.", hi="Start.", title="start"),
     step(arrays=[arr([5, "_", "_"], "arr", ptr={"top": 0}, ok=[0])], vars={"top": 0}, changed=["top"], check="push 5 → arr[0] = 5", en="++top then write.", hi="++top phir likho.", title="push 5"),
     step(arrays=[arr([5, 8, "_"], "arr", ptr={"top": 1}, ok=[1])], vars={"top": 1}, changed=["top"], check="push 8 → arr[1] = 8", en="Push again.", hi="Phir push.", title="push 8"),
     step(arrays=[arr([5, 8, "_"], "arr", ptr={"top": 1}, hl=[1])], vars={"top()": 8}, check="top() reads arr[1]", en="Peek.", hi="Peek.", title="top"),
     step(arrays=[arr([5, 8, "_"], "arr", ptr={"top": 0}, dim=[1])], vars={"popped": 8, "top": 0}, changed=["top"], check="pop → return arr[1], top = 0", en="8 is logically gone.", hi="8 logically gaya.", title="pop"),
     step(arrays=[arr([5, 8, "_"], "arr", dim=[0, 1])], vars={"popped": 5, "top": -1}, changed=["top"], check="pop → 5, top = -1", en="Empty again.", hi="Phir empty.", title="pop"),
     step(vars={"pop()": -1}, final=True, check="top == -1 → return -1", en="Underflow handled.", hi="Underflow handle.")]
DRY = {"array": {"input": "capacity 3: push 5, push 8, top, pop, pop, pop", "steps": o}}
