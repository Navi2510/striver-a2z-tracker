from dryhelp import step, arr
b = []; n = 13; c = 0
while n:
    c += n % 2
    b.append(step(arrays=[arr(list(format(n, "b")), "n", ok=[len(format(n, "b")) - 1] if n % 2 else None, hl=None if n % 2 else [len(format(n, "b")) - 1])], vars={"cnt": c}, changed=["cnt"] if n % 2 else None, check=f"{n} % 2 = {n % 2}", en="Look at the last digit.", hi="Last digit dekho.", title=f"n = {n}"))
    n //= 2
b.append(step(vars={"answer": c}, final=True, en="3 set bits.", hi="3 set bits."))
o = []; n = 13; c = 0
while n:
    m = n & (n - 1); c += 1
    o.append(step(arrays=[arr(list(format(n, "04b")), "n"), arr(list(format(m, "04b")), "n & (n−1)")], vars={"cnt": c}, changed=["cnt"], check=f"{n} & {n - 1} = {m}", en="Lowest 1 removed.", hi="Lowest 1 hata.", title=f"step {c}"))
    n = m
o.append(step(vars={"answer": c}, final=True, en="3 iterations = 3 set bits.", hi="3 iterations = 3 set bits."))
DRY = {"brute": {"input": "n = 13", "steps": b}, "better": {"input": "n = 13", "steps": b}, "optimal": {"input": "n = 13", "steps": o}}
