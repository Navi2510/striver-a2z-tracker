from dryhelp import rec
s = []; st = []; out = []
for i in range(1, 5):
    st.append(f"f({i})")
    if i > 3:
        s.append(rec(st, out, check=f"{i} > 3 ✅ base case", en="Base case → return.", hi="Base case → return.", title=f"f({i})"))
    else:
        out.append("Raj")
        s.append(rec(st, out, outok=[len(out)-1], check=f"{i} > 3 ❌ → print, call f({i+1})", en=f"Print #{i}.", hi=f"Print #{i}.", title=f"f({i})"))
s.append(rec([], out, outok=[0, 1, 2], final=True, en="All frames returned. Printed 3 times.", hi="Saare frames return. 3 baar print."))
DRY = {"optimal": {"input": 'name = "Raj", n = 3', "steps": s}}
