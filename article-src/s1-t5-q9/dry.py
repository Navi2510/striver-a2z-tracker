from dryhelp import rec, step
s = []; st = []
def f(n):
    st.append(f"f({n})")
    if n <= 1:
        s.append(rec(list(st), check=f"base case → {n}", vars={"returns": n}, en=f"f({n}) = {n}.", hi=f"f({n}) = {n}.", title=f"f({n})"))
        st.pop(); return n
    s.append(rec(list(st), check=f"needs f({n-1}) + f({n-2})", en=f"Call f({n-1}) first.", hi=f"Pehle f({n-1}) call.", title=f"f({n})"))
    a = f(n - 1); b = f(n - 2)
    s.append(rec(list(st), check=f"f({n}) = {a} + {b} = {a+b}", vars={"returns": a + b}, changed=["returns"], en=f"Both children returned → {a+b}.", hi=f"Dono children return → {a+b}.", title=f"f({n}) done"))
    st.pop(); return a + b
f(4)
s.append(rec([], vars={"answer": 3}, final=True, en="f(4) = 3 after 9 calls (f(2) computed twice).", hi="9 calls ke baad f(4) = 3 (f(2) do baar compute)."))
o = [step(vars={"prev2": 0, "prev": 1}, en="F(0), F(1).", hi="F(0), F(1).", title="init")]
p2, p = 0, 1
for i in range(2, 5):
    c = p + p2; p2, p = p, c
    o.append(step(vars={"i": i, "prev2": p2, "prev": p}, changed=["prev2", "prev"], check=f"cur = {p2} + {c - p2} = {c}", en=f"F({i}) = {c}.", hi=f"F({i}) = {c}.", title=f"i = {i}"))
o.append(step(vars={"answer": 3}, final=True, en="Return prev = 3.", hi="prev = 3 return."))
DRY = {"brute": {"input": "n = 4", "steps": s}, "optimal": {"input": "n = 4", "steps": o}}
