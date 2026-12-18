from dryhelp import rec
n = 3
s = []; st = []; out = []
for i in range(n, -1, -1):
    st.append(f"f({i})")
    if i < 1:
        s.append(rec(st, out, check="0 < 1 ✅ return", en="Base case.", hi="Base case.", title="f(0)"))
    else:
        out.append(i); s.append(rec(st, out, outok=[len(out)-1], check=f"print {i}, call f({i-1})", en=f"Print {i} on the way down.", hi=f"Neeche jaate {i} print.", title=f"f({i})"))
s.append(rec([], out, outok=list(range(n)), final=True, en="Output [3, 2, 1].", hi="Output [3, 2, 1]."))
b = []; st = []; out = []
for i in range(1, n + 2):
    st.append(f"f({i})")
    b.append(rec(st, out, check=(f"{i} > 3 ✅ return" if i > n else f"call f({i+1}) first"), en=("Base case, start returning." if i > n else "Go deeper first."), hi=("Base case, ab return." if i > n else "Pehle aur upar jao."), title=f"f({i})"))
st.pop()
for i in range(n, 0, -1):
    out.append(i)
    b.append(rec(st, out, outok=[len(out)-1], check=f"f({i+1}) returned → print {i}", en=f"Back in f({i}): print {i}.", hi=f"Wapas f({i}) me: {i} print.", title=f"return to f({i})"))
    st.pop()
b.append(rec([], out, outok=list(range(n)), final=True, en="Output [3, 2, 1].", hi="Output [3, 2, 1]."))
DRY = {"forward": {"input": "n = 3", "steps": s}, "backtrack": {"input": "n = 3", "steps": b}}
