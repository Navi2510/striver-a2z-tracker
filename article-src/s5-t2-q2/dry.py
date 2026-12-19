from dryhelp import step
S = list("(1)+((2))+(((3)))")
o = []; d = a = 0
for i, c in enumerate(S):
    if c == '(':
        d += 1; a = max(a, d)
        o.append(step(S, name="s", ptr={"i": i}, ok=[i], vars={"depth": d, "ans": a}, changed=["depth", "ans"] if d == a else ["depth"], check=f"'(' → depth {d}", en="Open bracket.", hi="Bracket khula.", title=f"i = {i}"))
    elif c == ')':
        d -= 1
        o.append(step(S, name="s", ptr={"i": i}, hl=[i], vars={"depth": d, "ans": a}, changed=["depth"], check=f"')' → depth {d}", en="Close bracket.", hi="Bracket band.", title=f"i = {i}"))
o.append(step(S, name="s", vars={"answer": a}, final=True, en="Peak depth 3.", hi="Peak depth 3."))
b = []; st = []; a = 0
for i, c in enumerate(S):
    if c == '(':
        st.append('('); a = max(a, len(st))
        b.append(step(arrays=[{"name": "s", "vals": S, "ptr": {"i": i}, "ok": [i]}, {"name": "stack", "vals": st[:] or ["∅"]}], vars={"ans": a}, check=f"push → size {len(st)}", en="Push.", hi="Push.", title=f"i = {i}"))
    elif c == ')':
        st.pop()
        b.append(step(arrays=[{"name": "s", "vals": S, "ptr": {"i": i}, "hl": [i]}, {"name": "stack", "vals": st[:] or ["∅"]}], vars={"ans": a}, check=f"pop → size {len(st)}", en="Pop.", hi="Pop.", title=f"i = {i}"))
b.append(step(S, name="s", vars={"answer": a}, final=True, en="Max stack size 3.", hi="Max stack size 3."))
I = 's = "(1)+((2))+(((3)))"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
