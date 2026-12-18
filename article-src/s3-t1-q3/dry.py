from dryhelp import step
A = [1, 2, 5, 3, 6]; n = len(A); D = {}
st = []
for i in range(n):
    bad = None
    for j in range(i+1, n):
        b = A[j] < A[i]
        st.append(step(A, ptr={"i": i, "j": j}, hl=[i, j], check=f"arr[{j}]={A[j]} < arr[{i}]={A[i]} " + ("✅ drop!" if b else "❌"),
                       en=("A later element is smaller → return false." if b else "Fine, move j."), hi=("Baad wala element chhota hai → false return." if b else "Theek hai, j aage badhao."), title=f"i = {i}, j = {j}"))
        if b: bad = (i, j); break
    if bad: break
st.append(step(A, hl=list(bad), vars={"answer": "false"}, changed=["answer"], final=True, en="Not sorted.", hi="Sorted nahi hai."))
D["brute"] = {"input": "arr = [1, 2, 5, 3, 6]", "steps": st}
st = []
for i in range(1, n):
    b = A[i] < A[i-1]
    st.append(step(A, ptr={"i-1": i-1, "i": i}, hl=[i-1, i], check=f"arr[{i}]={A[i]} < arr[{i-1}]={A[i-1]} " + ("✅ drop!" if b else "❌"),
                   en=("Value dropped → return false." if b else "Going up (or equal), continue."), hi=("Value giri → false return." if b else "Upar ja raha hai (ya barabar), aage chalo."), title=f"i = {i}"))
    if b: break
st.append(step(A, hl=[i-1, i], vars={"answer": "false"}, changed=["answer"], final=True, en="Not sorted — found a drop at index 3.", hi="Sorted nahi — index 3 pe drop mila."))
D["optimal"] = {"input": "arr = [1, 2, 5, 3, 6]", "steps": st}
DRY = D
