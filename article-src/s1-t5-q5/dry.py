from dryhelp import rec
p = []; st = []; s = 0
for i in range(3, -1, -1):
    st.append(f"f({i},{s})")
    if i < 1:
        p.append(rec(st, check="0 < 1 ✅ answer = 6", en="Base case: the carried sum is the answer.", hi="Base case: carried sum hi answer.", vars={"answer": 6}, changed=["answer"], title="f(0, 6)"))
    else:
        p.append(rec(st, check=f"call f({i-1}, {s}+{i}={s+i})", en=f"Add {i} to the sum and pass it down.", hi=f"Sum me {i} jodo aur neeche do.", vars={"sum": s + i}, changed=["sum"], title=f"f({i}, {s})")); s += i
p.append(rec([], final=True, vars={"answer": 6}, en="Return 6.", hi="6 return karo."))
f = []; st = []
for i in range(3, -1, -1):
    st.append(f"sum({i})")
    f.append(rec(st, check=("sum(0) = 0 ✅" if i == 0 else f"needs sum({i-1})"), en=("Base case returns 0." if i == 0 else f"Wait for sum({i-1})."), hi=("Base case 0 return." if i == 0 else f"sum({i-1}) ka intezaar."), title=f"sum({i})"))
st.pop(); acc = 0
for i in range(1, 4):
    acc += i
    f.append(rec(st, check=f"sum({i}) = {i} + {acc - i} = {acc}", vars={f"sum({i})": acc}, changed=[f"sum({i})"], en=f"Returns {acc}.", hi=f"{acc} return.", title=f"return sum({i})"))
    st.pop()
f.append(rec([], final=True, vars={"answer": 6}, en="sum(3) = 6.", hi="sum(3) = 6."))
g = [rec(None, check="3 × 4 / 2 = 6", vars={"answer": 6}, final=True, en="Direct formula.", hi="Seedha formula.")]
DRY = {"parameterised": {"input": "n = 3", "steps": p}, "functional": {"input": "n = 3", "steps": f}, "formula": {"input": "n = 3", "steps": g}}
