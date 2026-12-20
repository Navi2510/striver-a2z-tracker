from dryhelp import step, arr
o = [step(arrays=[arr([2, 3, 2, 5, 2, 7, 2, 3, 2, 11, 2], "spf[2..12]")], check="built once by the sieve", en="Smallest prime factor table.", hi="Smallest prime factor table.", title="table"),
     step(arrays=[arr([2], "factors of 12", ok=[0])], vars={"n": 6}, changed=["n"], check="spf[12] = 2 → 12 / 2 = 6", en="Peel 2.", hi="2 nikalo.", title="12"),
     step(arrays=[arr([2, 2], "factors of 12", ok=[1])], vars={"n": 3}, changed=["n"], check="spf[6] = 2 → 3", en="Peel 2.", hi="2 nikalo.", title="6"),
     step(arrays=[arr([2, 2, 3], "factors of 12", ok=[2])], vars={"n": 1}, changed=["n"], final=True, check="spf[3] = 3 → 1", en="[2, 2, 3] in 3 steps.", hi="3 steps me [2, 2, 3].")]
b = [step(vars={"n": 3, "factors": "2, 2"}, check="i = 2: 12 → 6 → 3", en="Trial division.", hi="Trial division.", title="i = 2"),
     step(vars={"factors": "2, 2, 3"}, final=True, check="3·3 > 3 → leftover 3", en="Repeated for every query.", hi="Har query pe repeat.")]
DRY = {"brute": {"input": "query 12", "steps": b}, "optimal": {"input": "queries up to 12, factorise 12", "steps": o}}
