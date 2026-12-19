from dryhelp import step, ll, arr
A = [1, 2, 3, 4, 5]; C = 2
nxt = lambda i: i + 1 if i + 1 < 5 else C
b = []; seen = []; t = 0
while t not in seen:
    seen.append(t)
    b.append(step(arrays=[ll(A, ptr={"temp": t}, cycle=C, hl=[t]), arr([A[x] for x in seen], "seen")], check=f"{A[t]} not in seen → add", en="New node: remember it.", hi="Naya node: yaad rakho.", title=f"visit {A[t]}"))
    t = nxt(t)
b.append(step(arrays=[ll(A, ptr={"temp": t}, cycle=C, ok=[t]), arr([A[x] for x in seen], "seen", ok=[seen.index(t)])], vars={"answer": "true"}, final=True, check=f"{A[t]} already in seen", en="Came back to 3 → loop.", hi="3 pe wapas aaye → loop."))
o = [step(arrays=[ll(A, ptr={"slow,fast": 0}, cycle=C)], check="both at head", en="Start.", hi="Start.", title="start")]
s = f = 0; it = 0
while True:
    s = nxt(s); f = nxt(nxt(f)); it += 1
    if s == f:
        o.append(step(arrays=[ll(A, ptr={"slow,fast": s}, cycle=C, ok=[s])], check=f"slow == fast at {A[s]}", vars={"answer": "true"}, final=True, en="They met → loop.", hi="Mil gaye → loop."))
        break
    o.append(step(arrays=[ll(A, ptr={"slow": s, "fast": f}, cycle=C)], check=f"slow {A[s]}, fast {A[f]} — not equal", en="slow +1, fast +2.", hi="slow +1, fast +2.", title=f"iter {it}"))
DRY = {"brute": {"input": "1 → 2 → 3 → 4 → 5, 5.next = 3", "steps": b}, "optimal": {"input": "1 → 2 → 3 → 4 → 5, 5.next = 3", "steps": o}}
