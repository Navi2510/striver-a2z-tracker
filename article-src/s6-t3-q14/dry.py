from dryhelp import step, ll, rec
b = [step(arrays=[ll([9, 9, 1], name="reversed")], vars={"carry": 1}, check="reverse 1 → 9 → 9", en="Units digit first.", hi="Units digit pehle.", title="reverse"),
     step(arrays=[ll([0, 9, 1], name="reversed", ptr={"temp": 0}, ok=[0])], vars={"carry": 1}, check="9 + 1 = 10 → 0, carry 1", en="Carry continues.", hi="Carry aage.", title="digit 1"),
     step(arrays=[ll([0, 0, 1], name="reversed", ptr={"temp": 1}, ok=[0, 1])], vars={"carry": 1}, check="9 + 1 = 10 → 0, carry 1", en="Again.", hi="Phir se.", title="digit 2"),
     step(arrays=[ll([0, 0, 2], name="reversed", ptr={"temp": 2}, ok=[0, 1, 2])], vars={"carry": 0}, changed=["carry"], check="1 + 1 = 2 → 2, carry 0 → stop", en="Carry absorbed.", hi="Carry absorb.", title="digit 3"),
     step(arrays=[ll([2, 0, 0])], check="reverse back; carry 0 → no new node", en="Restore order.", hi="Order restore.", title="reverse back"),
     step(arrays=[ll([2, 0, 0])], final=True, en="199 + 1 = 200", hi="199 + 1 = 200")]
o = [rec(["h(1)", "h(9)", "h(9)", "h(null)"], extra=[ll([1, 9, 9])], check="h(null) returns 1", en="Go to the end; +1 enters there.", hi="End tak jao; +1 wahan enter.", title="base"),
     rec(["h(1)", "h(9)", "h(9)"], extra=[ll([1, 9, 0], ok=[2])], vars={"carry": 1}, check="9 + 1 = 10 → 0, return 1", en="Last digit.", hi="Last digit.", title="units"),
     rec(["h(1)", "h(9)"], extra=[ll([1, 0, 0], ok=[1, 2])], vars={"carry": 1}, check="9 + 1 = 10 → 0, return 1", en="Tens.", hi="Tens.", title="tens"),
     rec(["h(1)"], extra=[ll([2, 0, 0], ok=[0, 1, 2])], vars={"carry": 0}, changed=["carry"], check="1 + 1 = 2 → 2, return 0", en="Hundreds.", hi="Hundreds.", title="hundreds"),
     rec([], extra=[ll([2, 0, 0])], vars={"answer": "2 → 0 → 0"}, final=True, en="carry 0 → same head.", hi="carry 0 → same head.")]
DRY = {"brute": {"input": "1 → 9 → 9", "steps": b}, "optimal": {"input": "1 → 9 → 9", "steps": o}}
