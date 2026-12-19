from dryhelp import step, ll, arr
A = [1, 2, 3, 2, 1]
b = [step(arrays=[ll(A, ok=list(range(5))), arr(A, "stack")], check="push all", en="Stack top = last value.", hi="Stack top = last value.", title="push")]
st = A[:]
for i in range(5):
    v = st.pop()
    b.append(step(arrays=[ll(A, ptr={"temp": i}, ok=[i]), arr(st or ["∅"], "stack")], check=f"{A[i]} == pop() {v} ✅", en="Match.", hi="Match.", title=f"node {i}"))
b.append(step(arrays=[ll(A)], vars={"answer": "true"}, final=True, en="All matched.", hi="Sab match."))
o = [step(arrays=[ll(A, ptr={"slow,fast": 0})], check="find first-half end", en="Start.", hi="Start.", title="start"),
     step(arrays=[ll(A, ptr={"slow": 1, "fast": 2})], check="slow 2, fast 3", en="slow +1, fast +2.", hi="slow +1, fast +2.", title="iter 1"),
     step(arrays=[ll(A, ptr={"slow": 2, "fast": 4})], check="fast.next == null → stop; slow = 3", en="slow at the middle.", hi="slow middle pe.", title="iter 2"),
     step(arrays=[ll([1, 2, 3], name="first half", ptr={"a": 0}), ll([1, 2], name="second (reversed)", ptr={"b": 0})], check="second = reverse(2 → 1) = 1 → 2", en="Second half reversed.", hi="Second half reverse.", title="reverse"),
     step(arrays=[ll([1, 2, 3], name="first half", ptr={"a": 0}, ok=[0]), ll([1, 2], name="second (reversed)", ptr={"b": 0}, ok=[0])], check="1 == 1 ✅", en="Compare.", hi="Compare.", title="cmp 1"),
     step(arrays=[ll([1, 2, 3], name="first half", ptr={"a": 1}, ok=[0, 1]), ll([1, 2], name="second (reversed)", ptr={"b": 1}, ok=[0, 1])], check="2 == 2 ✅; b → null", en="Second half done.", hi="Second half done.", title="cmp 2"),
     step(arrays=[ll(A)], vars={"answer": "true"}, final=True, check="restore: slow.next = reverse(second)", en="Palindrome; list restored.", hi="Palindrome; list restore.")]
DRY = {"brute": {"input": "1 → 2 → 3 → 2 → 1", "steps": b}, "optimal": {"input": "1 → 2 → 3 → 2 → 1", "steps": o}}
