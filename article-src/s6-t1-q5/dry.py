from dryhelp import step, ll, rec
A = [1, 2, 3, 4]
it = [step(arrays=[ll(A, ptr={"temp": i}, ok=[i] if A[i] == 3 else None, hl=None if A[i] == 3 else [i])], check=f"{A[i]} == 3? " + ("yes ✅" if A[i] == 3 else "no"), en="Compare and move.", hi="Compare karke aage.", title=f"node {i}") for i in range(3)]
it.append(step(arrays=[ll(A, ok=[2])], vars={"answer": "true"}, final=True, en="Found 3.", hi="3 mila."))
r = [rec([f"search({v})" for v in A[:i + 1]], extra=[ll(A, hl=[i] if i < 2 else None, ok=[2] if i == 2 else None)], check=(f"{A[i]} ≠ 3 → recurse" if i < 2 else "3 == 3 → return true"), en="Check this node.", hi="Is node ko check karo.", title=f"call {i+1}") for i in range(3)]
r.append(rec([], extra=[ll(A, ok=[2])], vars={"answer": "true"}, final=True, en="true travels back up.", hi="true wapas upar jaata."))
DRY = {"iterative": {"input": "1 → 2 → 3 → 4, key = 3", "steps": it}, "recursive": {"input": "1 → 2 → 3 → 4, key = 3", "steps": r}}
