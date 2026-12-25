from dryhelp import step, ll, arr
A = [1, 2, 3, 4, 5]; C = 2
nxt = lambda i: i + 1 if i + 1 < 5 else C
b = []; fs = {}; t = 0; timer = 1
while t not in fs:
    fs[t] = timer
    b.append(step(arrays=[ll(A, ptr={"temp": t}, cycle=C, hl=[t])], vars={"timer": timer, "map": ", ".join(f"{A[k]}:{v}" for k, v in fs.items())}, changed=["map"], check=f"first visit of {A[t]} at time {timer}", en="Record the time.", hi="Time record karo.", title=f"t = {timer}"))
    t = nxt(t); timer += 1
b.append(step(arrays=[ll(A, ptr={"temp": t}, cycle=C, ok=[t])], vars={"timer": timer, "answer": timer - fs[t]}, final=True, check=f"{A[t]} seen at {fs[t]} → {timer} − {fs[t]} = {timer - fs[t]}", en="Loop length 3.", hi="Loop length 3."))
o = []; s = f = 0
while True:
    s = nxt(s); f = nxt(nxt(f))
    if s == f: break
o.append(step(arrays=[ll(A, ptr={"slow,fast": s}, cycle=C, hl=[s])], check=f"Floyd: met at {A[s]}", en="Inside the loop.", hi="Loop ke andar.", title="meet"))
t = nxt(s); cnt = 1
while t != s:
    o.append(step(arrays=[ll(A, ptr={"slow": s, "temp": t}, cycle=C)], vars={"cnt": cnt}, changed=["cnt"], check=f"temp = {A[t]} ≠ slow", en="Keep walking.", hi="Chalte raho.", title=f"cnt {cnt}"))
    cnt += 1; t = nxt(t)
o.append(step(arrays=[ll(A, ptr={"slow,temp": s}, cycle=C, ok=[s])], vars={"cnt": cnt}, changed=["cnt"], check="temp == slow → stop", en="Back at the meeting node.", hi="Meeting node pe wapas.", title="lap done"))
o.append(step(arrays=[ll(A, cycle=C, ok=[2, 3, 4])], vars={"answer": cnt}, final=True, en="3 nodes in the loop.", hi="Loop me 3 nodes."))
DRY = {"brute": {"input": "1 → 2 → 3 → 4 → 5, 5.next = 3", "steps": b}, "optimal": {"input": "1 → 2 → 3 → 4 → 5, 5.next = 3", "steps": o}}
