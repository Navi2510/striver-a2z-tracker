from dryhelp import step, ll
A = [1, 2, 3, 4, 5]
b = [step(arrays=[ll(A, ok=list(range(5)))], vars={"n": 5}, check="n = 5; middle index 2", en="Count.", hi="Count.", title="count"),
     step(arrays=[ll(A, ptr={"temp": 1}, dim=[2])], check="n/2 − 1 = 1 move → temp = 2", en="Stand before the middle.", hi="Middle ke pehle khade ho.", title="walk"),
     step(arrays=[ll([1, 2, 4, 5], ptr={"temp": 1})], check="temp.next = temp.next.next", en="Skip 3.", hi="3 skip.", title="skip"),
     step(arrays=[ll([1, 2, 4, 5])], final=True, en="1 → 2 → 4 → 5", hi="1 → 2 → 4 → 5")]
o = [step(arrays=[ll(A, ptr={"slow": 0, "fast": 2})], check="slow = head, fast = head.next.next", en="Head start of 2.", hi="2 ka head start.", title="start"),
     step(arrays=[ll(A, ptr={"slow": 1, "fast": 4})], check="slow 2, fast 5; fast.next == null → stop", en="One iteration.", hi="Ek iteration.", title="iter 1"),
     step(arrays=[ll([1, 2, 4, 5], ptr={"slow": 1})], check="slow.next = slow.next.next", en="Delete 3.", hi="3 delete.", title="skip"),
     step(arrays=[ll([1, 2, 4, 5])], final=True, en="1 → 2 → 4 → 5", hi="1 → 2 → 4 → 5")]
DRY = {"brute": {"input": "1 → 2 → 3 → 4 → 5", "steps": b}, "optimal": {"input": "1 → 2 → 3 → 4 → 5", "steps": o}}
