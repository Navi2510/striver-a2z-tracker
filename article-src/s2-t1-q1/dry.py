from dryhelp import step
a = [13, 46, 24, 52, 20, 9]; n = len(a); s = []
for i in range(n - 1):
    mini = min(range(i, n), key=lambda k: a[k])
    pre = a[:]
    a[i], a[mini] = a[mini], a[i]
    s.append(step(a, ptr={"i": i, "mini": mini} if mini != i else {"i,mini": i}, hl=[i, mini] if mini != i else [i], ok=list(range(i)), check=f"min(arr[{i}..{n-1}]) = {pre[mini]} at {mini} → swap arr[{i}], arr[{mini}]",
                   en=(f"Smallest of the rest is {pre[mini]}; swap it into index {i}." if mini != i else f"{pre[i]} is already the smallest; nothing moves."), hi=(f"Baaki me sabse chhota {pre[mini]}; index {i} pe swap." if mini != i else f"{pre[i]} pehle se sabse chhota; kuch nahi hila."), title=f"round i = {i}"))
s.append(step(a, ok=list(range(n)), final=True, en=f"Sorted {a}.", hi=f"Sorted {a}."))
DRY = {"optimal": {"input": "arr = [13, 46, 24, 52, 20, 9]", "steps": s}}
