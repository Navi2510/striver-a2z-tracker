from dryhelp import step, arr
A = [4, 2, 4, 5, 2, 3, 3, 1]
b = [step(arrays=[arr(A, "arr"), arr(["4:2", "2:2", "5:1", "3:2", "1:1"], "freq", ok=[2, 4])], vars={"answer": "[5, 1]"}, final=True, check="odd counts: 5 and 1", en="Map lookup.", hi="Map lookup.")]
o = [step(arrays=[arr(A, "arr")], vars={"xr": 4}, check="XOR of all = 5 ^ 1 = 4 (100)", en="Pairs cancel.", hi="Pairs cancel.", title="xor all"),
     step(vars={"xr": "100", "−xr": "…11100", "rightmost": 4}, check="4 & −4 = 4 → bit 2", en="A bit where 5 and 1 differ.", hi="Bit jahan 5 aur 1 alag.", title="rightmost"),
     step(arrays=[arr(A, "arr", ok=[0, 2, 3], dim=[1, 4, 5, 6, 7])], vars={"b1": 5}, check="bit 2 set: 4, 4, 5 → 5", en="Group 1.", hi="Group 1.", title="group 1"),
     step(arrays=[arr(A, "arr", ok=[1, 4, 5, 6, 7], dim=[0, 2, 3])], vars={"b2": 1}, check="bit 2 clear: 2, 2, 3, 3, 1 → 1", en="Group 2.", hi="Group 2.", title="group 2"),
     step(vars={"answer": "[5, 1]"}, final=True, en="Larger first.", hi="Badi pehle.")]
DRY = {"brute": {"input": "[4, 2, 4, 5, 2, 3, 3, 1]", "steps": b}, "optimal": {"input": "[4, 2, 4, 5, 2, 3, 3, 1]", "steps": o}}
