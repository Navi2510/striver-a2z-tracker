from dryhelp import step, ll, arr
A = [1, 2, 3]
d = lambda v, **k: ll(v, link="d", **k)
b = []
for i in range(3):
    b.append(step(arrays=[d(A, ptr={"temp": i}, hl=[i]), arr(A[:i + 1], "stack")], check=f"push {A[i]}", en="Pass 1: push every value.", hi="Pass 1: har value push karo.", title=f"push {A[i]}"))
cur = A[:]
for i in range(3):
    cur[i] = A[2 - i]
    b.append(step(arrays=[d(cur, ptr={"temp": i}, ok=list(range(i + 1))), arr(A[:2 - i] or ["∅"], "stack")], check=f"temp.data = pop() = {A[2 - i]}", en="Pass 2: overwrite with popped values.", hi="Pass 2: popped values se overwrite karo.", title=f"pop {A[2 - i]}"))
b.append(step(arrays=[d([3, 2, 1])], final=True, en="Values reversed: 3 ⇄ 2 ⇄ 1", hi="Values reverse: 3 ⇄ 2 ⇄ 1"))
o = [step(arrays=[d(A, ptr={"cur": 0}, hl=[0])], vars={"last": "null"}, check="last = cur.prev; cur.prev = cur.next; cur.next = last", en="Swap 1's prev and next: 1.next = null, 1.prev = 2.", hi="1 ke prev aur next swap: 1.next = null, 1.prev = 2.", title="swap at 1"),
     step(arrays=[d(A, ptr={"cur": 1}, hl=[1], ok=[0])], vars={"last": "1"}, changed=["last"], check="cur = cur.prev (old next) → 2; swap", en="Move using prev (it now holds the old next).", hi="prev se aage jao (usme ab purana next hai).", title="swap at 2"),
     step(arrays=[d(A, ptr={"cur": 2}, hl=[2], ok=[0, 1])], vars={"last": "2"}, changed=["last"], check="cur = 3; swap → 3.next = 2, 3.prev = null", en="Last node swapped.", hi="Last node swap.", title="swap at 3"),
     step(arrays=[d([3, 2, 1], ptr={"head": 0})], vars={"last": "2"}, check="cur = null → stop; new head = last.prev = 3", en="last.prev is the old tail = new head.", hi="last.prev purana tail = naya head.", title="new head"),
     step(arrays=[d([3, 2, 1])], final=True, en="3 ⇄ 2 ⇄ 1 (links reversed)", hi="3 ⇄ 2 ⇄ 1 (links reverse)")]
DRY = {"brute": {"input": "1 ⇄ 2 ⇄ 3", "steps": b}, "optimal": {"input": "1 ⇄ 2 ⇄ 3", "steps": o}}
