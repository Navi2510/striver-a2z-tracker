from dryhelp import step, ll
A = [1, 2, 3, 4, 5]
b = [step(arrays=[ll(A, ok=list(range(5)))], vars={"n": 5}, check="pass 1: n = 5", en="Count the nodes.", hi="Nodes count karo.", title="count"),
     step(arrays=[ll(A, ptr={"temp": 0})], vars={"n": 5, "steps": "0 / 2"}, check="n/2 = 2 steps to walk", en="Start from head.", hi="Head se start.", title="walk"),
     step(arrays=[ll(A, ptr={"temp": 1})], vars={"steps": "1 / 2"}, changed=["steps"], check="temp = temp.next", en="One step.", hi="Ek step.", title="step 1"),
     step(arrays=[ll(A, ptr={"temp": 2}, ok=[2])], vars={"steps": "2 / 2"}, changed=["steps"], check="temp = temp.next", en="Two steps → node 3.", hi="Do steps → node 3.", title="step 2"),
     step(arrays=[ll(A, ok=[2])], vars={"answer": 3}, final=True, en="Middle = 3.", hi="Middle = 3.")]
o = []; s = f = 0
o.append(step(arrays=[ll(A, ptr={"slow,fast": 0})], check="both at head", en="Start together.", hi="Saath start.", title="start"))
while f < len(A) and f + 1 < len(A):
    s += 1; f += 2
    pt = {"slow": s}
    if f < len(A): pt["fast"] = f
    o.append(step(arrays=[ll(A, ptr=pt, end=None if f < len(A) else "null ← fast")], check=f"slow → {A[s]}, fast → " + (str(A[f]) if f < len(A) else "null"), en="slow +1, fast +2.", hi="slow +1, fast +2.", title=f"iter {s}"))
o.append(step(arrays=[ll(A, ptr={"slow": s}, ok=[s])], check="fast.next == null → stop", vars={"answer": A[s]}, final=True, en="slow is at the middle.", hi="slow middle pe hai."))
DRY = {"brute": {"input": "1 → 2 → 3 → 4 → 5", "steps": b}, "optimal": {"input": "1 → 2 → 3 → 4 → 5", "steps": o}}
