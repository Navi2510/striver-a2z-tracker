from dryhelp import step, ll, arr
A = [1, 2, 3]
b = [step(arrays=[ll(A, ptr={"temp": i}, hl=[i]), arr(A[:i + 1], "stack")], check=f"push {A[i]}", en="Pass 1: push.", hi="Pass 1: push.", title=f"push {A[i]}") for i in range(3)]
cur = A[:]
for i in range(3):
    cur[i] = A[2 - i]
    b.append(step(arrays=[ll(cur, ptr={"temp": i}, ok=list(range(i + 1))), arr(A[:2 - i] or ["∅"], "stack")], check=f"temp.val = pop() = {A[2 - i]}", en="Pass 2: pop into nodes.", hi="Pass 2: nodes me pop.", title=f"pop {A[2 - i]}"))
b.append(step(arrays=[ll([3, 2, 1])], final=True, en="3 → 2 → 1", hi="3 → 2 → 1"))
o = []
for i in range(3):
    rev = A[:i + 1][::-1]
    rest = A[i + 1:]
    o.append(step(arrays=[ll(rev, name="reversed (prev)", ptr={"prev": 0}, ok=[0]), ll(rest or [], name="rest (temp)", ptr={"temp": 0} if rest else None)],
                  check=f"front = {rest[0] if rest else 'null'}; {A[i]}.next = {A[i-1] if i else 'null'}; prev = {A[i]}; temp = {rest[0] if rest else 'null'}",
                  en=f"Node {A[i]} now points back.", hi=f"Node {A[i]} ab peeche point karta.", title=f"flip {A[i]}"))
o.append(step(arrays=[ll([3, 2, 1], ptr={"prev": 0})], final=True, en="temp is null: prev = 3 is the new head.", hi="temp null: prev = 3 naya head."))
DRY = {"brute": {"input": "1 → 2 → 3", "steps": b}, "optimal": {"input": "1 → 2 → 3", "steps": o}}
