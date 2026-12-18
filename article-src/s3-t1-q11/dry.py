from dryhelp import step
A = [1, 1, 0, 1, 1, 1, 0, 1]; st = []; cnt = mx = 0
for i, x in enumerate(A):
    if x == 1:
        cnt += 1; old = mx; mx = max(mx, cnt)
        st.append(step(A, name="nums", ptr={"i": i}, hl=[i], ok=list(range(i-cnt+1, i)), vars={"cnt": cnt, "maxi": mx}, changed=["cnt"] + (["maxi"] if mx != old else []), check=f"nums[{i}] = 1 → cnt = {cnt}",
                       en=(f"Streak grows to {cnt}" + (f", new best {mx}." if mx != old else ".")), hi=(f"Streak {cnt} hui" + (f", naya best {mx}." if mx != old else ".")), title=f"i = {i}"))
    else:
        cnt = 0
        st.append(step(A, name="nums", ptr={"i": i}, hl=[i], vars={"cnt": cnt, "maxi": mx}, changed=["cnt"], check=f"nums[{i}] = 0 → cnt = 0", en="Streak broken, reset.", hi="Streak tooti, reset.", title=f"i = {i}"))
st.append(step(A, name="nums", ok=[3, 4, 5], vars={"answer": mx}, changed=["answer"], final=True, en="Longest run is index 3..5 → 3.", hi="Sabse lamba run index 3..5 → 3."))
DRY = {"optimal": {"input": "nums = [1, 1, 0, 1, 1, 1, 0, 1]", "steps": st}}
