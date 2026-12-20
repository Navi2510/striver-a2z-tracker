from dryhelp import step, arr
o = [step(arrays=[arr([1, 2, 3], "arr", ptr={"start": 0}, ok=[0, 1, 2])], vars={"end": 0, "count": 3}, check="push 1, 2, 3 → end wrapped to 0", en="Full.", hi="Full.", title="push ×3"),
     step(arrays=[arr(["_", 2, 3], "arr", ptr={"start": 1}, dim=[0])], vars={"popped": 1, "count": 2}, changed=["count"], check="pop → arr[0] = 1, start = 1", en="Front leaves.", hi="Front nikla.", title="pop"),
     step(arrays=[arr([4, 2, 3], "arr", ptr={"start": 1, "end": 1}, ok=[0])], vars={"count": 3}, changed=["count"], check="push 4 → arr[end = 0], end = 1", en="Reuses slot 0.", hi="Slot 0 reuse.", title="push 4"),
     step(arrays=[arr([4, "_", "_"], "arr", ptr={"start": 0}, dim=[1, 2])], vars={"popped": "2, 3", "count": 1}, check="pop → 2 (start 2), pop → 3 (start wraps to 0)", en="start wraps too.", hi="start bhi wrap.", title="pop ×2"),
     step(vars={"pop()": 4, "count": 0}, final=True, check="output order 1, 2, 3, 4", en="FIFO kept.", hi="FIFO bana raha.")]
DRY = {"circular": {"input": "cap 3: push 1,2,3, pop, push 4, pop, pop, pop", "steps": o}}
