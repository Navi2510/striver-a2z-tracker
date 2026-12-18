from dryhelp import step
x = 1221; s = []; dup = x; rev = 0
while dup:
    d = dup % 10; rev = rev * 10 + d; dup //= 10
    s.append(step(list(str(dup)) if dup else ["0"], name="dup", vars={"rev": rev}, changed=["rev"], check=f"rev = rev*10 + {d}", en=f"Move {d} into rev → {rev}.", hi=f"{d} ko rev me daalo → {rev}.", title=f"digit {d}"))
s.append(step(list("1221"), name="x", ok=[0, 1, 2, 3], vars={"answer": "true"}, changed=["answer"], check="rev 1221 == x 1221 ✅", final=True, en="Equal → palindrome.", hi="Barabar → palindrome."))
o = []; x = 1221; rev = 0
o.append(step(list(str(x)), name="x", vars={"rev": 0}, check="1221 % 10 != 0 ✅, not negative", en="Passes the quick checks.", hi="Quick checks pass.", title="checks"))
while x > rev:
    d = x % 10; rev = rev * 10 + d; x //= 10
    o.append(step(list(str(x)), name="x", vars={"rev": rev}, changed=["rev"], check=f"x > rev → move {d}", en=f"x = {x}, rev = {rev}.", hi=f"x = {x}, rev = {rev}.", title=f"move {d}"))
o.append(step(list(str(x)), name="x", ok=[0, 1], vars={"rev": rev, "answer": "true"}, changed=["answer"], check=f"x {x} > rev {rev} ❌ stop · x == rev ✅", final=True, en="Halves match → palindrome.", hi="Dono half match → palindrome."))
DRY = {"brute": {"input": "x = 1221", "steps": s}, "optimal": {"input": "x = 1221", "steps": o}}
