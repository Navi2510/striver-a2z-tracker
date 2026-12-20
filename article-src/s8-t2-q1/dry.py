from dryhelp import step, arr
b = []; c = 0
for i in range(4):
    a1 = (10 >> i) & 1; g1 = (7 >> i) & 1; c += a1 != g1
    b.append(step(arrays=[arr(list("1010"), "start", hl=[3 - i]), arr(list("0111"), "goal", hl=[3 - i])], vars={"bit": i, "cnt": c}, changed=["cnt"] if a1 != g1 else None, check=f"{a1} vs {g1}" + (" → differ" if a1 != g1 else " → same"), en="Compare position i.", hi="Position i compare.", title=f"bit {i}"))
b.append(step(vars={"answer": 3}, final=True, en="3 flips.", hi="3 flips."))
o = [step(arrays=[arr(list("1010"), "start"), arr(list("0111"), "goal"), arr(list("1101"), "start ^ goal", ok=[0, 1, 3])], check="10 ^ 7 = 13", en="1s mark the differences.", hi="1s differences dikhate.", title="xor"),
     step(arrays=[arr(list("1100"), "x after 1st &=")], vars={"cnt": 1}, changed=["cnt"], check="13 & 12 = 12", en="Remove one 1.", hi="Ek 1 hatao.", title="pop 1"),
     step(arrays=[arr(list("1000"), "x")], vars={"cnt": 2}, changed=["cnt"], check="12 & 11 = 8", en="Another.", hi="Ek aur.", title="pop 2"),
     step(arrays=[arr(list("0000"), "x")], vars={"cnt": 3, "answer": 3}, changed=["cnt"], final=True, check="8 & 7 = 0", en="3 flips.", hi="3 flips.")]
DRY = {"brute": {"input": "start = 10, goal = 7", "steps": b}, "optimal": {"input": "start = 10, goal = 7", "steps": o}}
