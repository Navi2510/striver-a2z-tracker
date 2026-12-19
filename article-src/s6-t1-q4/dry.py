from dryhelp import step, ll, rec
A = [3, 7, 1, 9]
it = [step(arrays=[ll(A, ptr={"temp": i}, ok=list(range(i + 1)))], vars={"cnt": i + 1}, changed=["cnt"], check=f"temp at {A[i]} → cnt = {i+1}", en="Count and move.", hi="Count karo aur aage.", title=f"node {i}") for i in range(4)]
it.append(step(arrays=[ll(A, end="null ← temp")], vars={"answer": 4}, final=True, en="temp is null: stop.", hi="temp null: stop."))
r = [rec([f"len({v})" for v in A[:i + 1]], extra=[ll(A, hl=[i])], en="Go deeper until null.", hi="null tak andar jao.", title=f"call {i+1}") for i in range(4)]
r.append(rec([f"len({v})" for v in A] + ["len(null)"], extra=[ll(A)], check="null → return 0", en="Base case.", hi="Base case.", title="base"))
for i in range(3, -1, -1):
    r.append(rec([f"len({v})" for v in A[:i]], extra=[ll(A, ok=list(range(i, 4)))], vars={"returned": 4 - i}, check=f"1 + {3 - i} = {4 - i}", en="Each call adds 1 on the way back.", hi="Har call wapas aate hue 1 add karti.", title=f"return from len({A[i]})"))
r.append(rec([], extra=[ll(A)], vars={"answer": 4}, final=True, en="4 nodes.", hi="4 nodes."))
DRY = {"iterative": {"input": "3 → 7 → 1 → 9", "steps": it}, "recursive": {"input": "3 → 7 → 1 → 9", "steps": r}}
