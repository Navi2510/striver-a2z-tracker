from dryhelp import step, ll, arr
A = [1, 2, 3, 4, 5, 6]; C = 2
nxt = lambda i: i + 1 if i + 1 < 6 else C
b = []; seen = []; t = 0
while t not in seen:
    seen.append(t)
    b.append(step(arrays=[ll(A, ptr={"temp": t}, cycle=C, hl=[t]), arr([A[x] for x in seen], "seen")], check=f"add {A[t]}", en="Remember.", hi="Yaad rakho.", title=f"visit {A[t]}"))
    t = nxt(t)
b.append(step(arrays=[ll(A, ptr={"temp": t}, cycle=C, ok=[t])], vars={"answer": A[t]}, final=True, check=f"{A[t]} seen before", en="First repeat = loop start.", hi="Pehla repeat = loop start."))
o = [step(arrays=[ll(A, ptr={"slow,fast": 0}, cycle=C)], en="Phase 1: Floyd.", hi="Phase 1: Floyd.", title="start")]
s = f = 0; it = 0
while True:
    s = nxt(s); f = nxt(nxt(f)); it += 1
    if s == f: break
    o.append(step(arrays=[ll(A, ptr={"slow": s, "fast": f}, cycle=C)], check=f"slow {A[s]}, fast {A[f]}", en="slow +1, fast +2.", hi="slow +1, fast +2.", title=f"iter {it}"))
o.append(step(arrays=[ll(A, ptr={"slow,fast": s}, cycle=C, hl=[s])], check=f"met at {A[s]}", en="Loop exists. Phase 2.", hi="Loop hai. Phase 2.", title="meet"))
s = 0
o.append(step(arrays=[ll(A, ptr={"slow": s, "fast": f}, cycle=C)], check="slow = head", en="Reset slow; both now move 1 step.", hi="slow reset; ab dono 1 step.", title="reset"))
while s != f:
    s = nxt(s); f = nxt(f)
    o.append(step(arrays=[ll(A, ptr={"slow,fast": s} if s == f else {"slow": s, "fast": f}, cycle=C, ok=[s] if s == f else None)], check=f"slow {A[s]}, fast {A[f]}" + (" → equal" if s == f else ""), en="Both +1.", hi="Dono +1.", title="phase 2"))
o.append(step(arrays=[ll(A, cycle=C, ok=[s])], vars={"answer": A[s]}, final=True, en="Loop starts at 3.", hi="Loop 3 se start."))
DRY = {"brute": {"input": "1..6, 6.next = 3", "steps": b}, "optimal": {"input": "1..6, 6.next = 3", "steps": o}}
