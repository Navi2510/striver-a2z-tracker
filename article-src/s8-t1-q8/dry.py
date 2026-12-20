from dryhelp import step
b = [step(vars={"sum": 3 * i, "q": i}, changed=["sum", "q"], check=f"{3 * (i - 1)} + 3 ≤ 22", en="One more 3.", hi="Ek aur 3.", title=f"q = {i}") for i in range(1, 8)]
b.append(step(vars={"answer": 7}, final=True, check="21 + 3 > 22 → stop", en="7 subtractions.", hi="7 subtractions."))
o = [step(vars={"n": 22, "d<<cnt": "3,6,12 (24 too big)", "cnt": 2}, check="largest 3·2^k ≤ 22 is 12", en="Find the biggest chunk.", hi="Sabse bada chunk.", title="round 1"),
     step(vars={"n": 10, "q": 4}, changed=["n", "q"], check="q += 4, n −= 12", en="4 copies at once.", hi="Ek saath 4 copies.", title="take 12"),
     step(vars={"n": 4, "q": 6}, changed=["n", "q"], check="largest ≤ 10 is 6 → q += 2", en="2 copies.", hi="2 copies.", title="take 6"),
     step(vars={"n": 1, "q": 7}, changed=["n", "q"], check="largest ≤ 4 is 3 → q += 1", en="1 copy.", hi="1 copy.", title="take 3"),
     step(vars={"answer": 7}, final=True, check="1 < 3 → stop", en="3 rounds instead of 7.", hi="7 ki jagah 3 rounds.")]
DRY = {"brute": {"input": "22 / 3", "steps": b}, "optimal": {"input": "22 / 3", "steps": o}}
