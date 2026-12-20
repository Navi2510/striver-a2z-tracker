from dryhelp import step, arr
o = []; sm = []; bg = []
for i in range(1, 7):
    if 36 % i == 0:
        sm.append(i)
        if i != 36 // i: bg.append(36 // i)
        o.append(step(arrays=[arr(sm, "small", ok=[len(sm) - 1]), arr(bg or ["∅"], "big")], check=f"{i} | 36 → pair ({i}, {36 // i})" + (" same" if i == 6 else ""), en="Take both.", hi="Dono lo.", title=f"i = {i}"))
    else:
        o.append(step(arrays=[arr(sm, "small"), arr(bg or ["∅"], "big")], check=f"36 % {i} ≠ 0", en="Skip.", hi="Skip.", title=f"i = {i}"))
o.append(step(arrays=[arr(sm + bg[::-1], "answer")], final=True, check="small + reverse(big)", en="Sorted divisors.", hi="Sorted divisors."))
b = [step(arrays=[arr([1, 2, 3, 4, 6, 9, 12, 18, 36], "divisors")], final=True, check="36 checks", en="Every i from 1 to 36 tested.", hi="1 se 36 tak har i test.")]
DRY = {"brute": {"input": "n = 36", "steps": b}, "optimal": {"input": "n = 36", "steps": o}}
