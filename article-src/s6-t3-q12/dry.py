from dryhelp import step, ll
A = [1, 0, 2, 1, 0]
b = [step(arrays=[ll(A, ok=list(range(5)))], vars={"cnt0": 2, "cnt1": 2, "cnt2": 1}, check="count values", en="Counts.", hi="Counts.", title="count"),
     step(arrays=[ll([0, 0, 1, 1, 2], ok=list(range(5)))], check="write 0,0,1,1,2", en="Overwrite.", hi="Overwrite.", title="write"),
     step(arrays=[ll([0, 0, 1, 1, 2])], final=True, en="0 → 0 → 1 → 1 → 2", hi="0 → 0 → 1 → 1 → 2")]
o = []; Z = []; O = []; W = []
for i, v in enumerate(A):
    (Z if v == 0 else O if v == 1 else W).append(v)
    o.append(step(arrays=[ll(A, ptr={"temp": i}, hl=[i]), ll(Z or [], name="zeros"), ll(O or [], name="ones"), ll(W or [], name="twos")], check=f"{v} → {['zeros', 'ones', 'twos'][v]}", en="Append to its bucket.", hi="Apni bucket me append.", title=f"node {i}"))
o.append(step(arrays=[ll([0, 0, 1, 1, 2], ok=[1, 3])], check="z.next = first 1; o.next = first 2; w.next = null", en="Join the buckets.", hi="Buckets jodo.", title="join"))
o.append(step(arrays=[ll([0, 0, 1, 1, 2])], final=True, en="0 → 0 → 1 → 1 → 2 (nodes moved)", hi="0 → 0 → 1 → 1 → 2 (nodes move hue)"))
DRY = {"brute": {"input": "1 → 0 → 2 → 1 → 0", "steps": b}, "optimal": {"input": "1 → 0 → 2 → 1 → 0", "steps": o}}
