from dryhelp import step
A = [6, 7, 8, 4, 1]; t = 4
st = []
for i, x in enumerate(A):
    ok = x == t
    st.append(step(A, ptr={"i": i}, hl=[i], dim=list(range(i)), vars={"target": t}, check=f"arr[{i}]={x} == {t} " + ("✅" if ok else "❌"),
                   en=("Match! return i." if ok else "Not it, move on."), hi=("Mil gaya! i return karo." if ok else "Ye nahi hai, aage badho."), title=f"i = {i}"))
    if ok: break
st.append(step(A, ok=[3], vars={"answer": 3}, changed=["answer"], final=True, en="Return 3.", hi="3 return karo."))
DRY = {"optimal": {"input": "arr = [6, 7, 8, 4, 1], target = 4", "steps": st}}
