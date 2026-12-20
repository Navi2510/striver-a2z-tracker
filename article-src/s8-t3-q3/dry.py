from dryhelp import step, arr
N = list(range(2, 21))
idx = lambda v: v - 2
o = [step(arrays=[arr(N, "2..20")], check="all start as 'maybe prime'", en="Start.", hi="Start.", title="start"),
     step(arrays=[arr(N, "2..20", ok=[0], dim=[idx(v) for v in range(4, 21, 2)])], check="2 prime → cross 4, 6, …, 20", en="Multiples of 2.", hi="2 ke multiples.", title="i = 2"),
     step(arrays=[arr(N, "2..20", ok=[0, 1], dim=[idx(v) for v in sorted(set(range(4, 21, 2)) | set(range(9, 21, 3)))])], check="3 prime → cross 9, 12, 15, 18", en="Start at 3·3.", hi="3·3 se start.", title="i = 3"),
     step(arrays=[arr(N, "2..20", ok=[idx(v) for v in [2, 3, 5, 7, 11, 13, 17, 19]], dim=[idx(v) for v in sorted(set(range(4, 21, 2)) | set(range(9, 21, 3)))])], check="i = 4 crossed; 5·5 = 25 > 20 → stop", vars={"primes": 8}, final=True, en="2 3 5 7 11 13 17 19", hi="2 3 5 7 11 13 17 19")]
b = [step(arrays=[arr([2, 3, 4, 5, 6, 7, 8, 9], "i < 10", ok=[0, 1, 3, 5], hl=[2, 4, 6, 7])], vars={"answer": 4}, final=True, check="trial-divide each", en="4 primes below 10.", hi="10 se neeche 4 primes.")]
DRY = {"brute": {"input": "n = 10", "steps": b}, "optimal": {"input": "numbers 2..20", "steps": o}}
