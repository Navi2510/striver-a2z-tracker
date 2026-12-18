from dryhelp import rec
f = []; st = []
for i in range(4, 0, -1):
    st.append(f"fact({i})")
    f.append(rec(st, check=("1 <= 1 ✅ return 1" if i == 1 else f"needs fact({i-1})"), en=("Base case." if i == 1 else f"Wait for fact({i-1})."), hi=("Base case." if i == 1 else f"fact({i-1}) ka intezaar."), title=f"fact({i})"))
st.pop(); acc = 1
for i in range(2, 5):
    acc *= i
    f.append(rec(st, check=f"fact({i}) = {i} × {acc // i} = {acc}", vars={f"fact({i})": acc}, changed=[f"fact({i})"], en=f"Returns {acc}.", hi=f"{acc} return.", title=f"return fact({i})"))
    st.pop()
f.append(rec([], final=True, vars={"answer": 24}, en="4! = 24.", hi="4! = 24."))
it = [rec(None, vars={"fact": 1}, en="Start with 1.", hi="1 se shuru.", title="init")]; acc = 1
for i in range(2, 5):
    acc *= i; it.append(rec(None, vars={"i": i, "fact": acc}, changed=["fact"], check=f"fact = {acc // i} × {i}", en=f"fact = {acc}.", hi=f"fact = {acc}.", title=f"i = {i}"))
it.append(rec(None, vars={"answer": 24}, final=True, en="Return 24.", hi="24 return."))
DRY = {"functional": {"input": "n = 4", "steps": f}, "iterative": {"input": "n = 4", "steps": it}}
