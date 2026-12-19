from dryhelp import step
A = list("Mr Ding"); n = len(A); o = []; st = 0
for i in range(n + 1):
    if i == n or A[i] == ' ':
        l, r = st, i - 1
        while l < r:
            A[l], A[r] = A[r], A[l]
            o.append(step(A, name="a", ptr={"l": l, "r": r}, ok=[l, r], dim=[x for x in range(n) if x < st or x >= i], check=f"swap a[{l}] and a[{r}]", en="Swap the ends, move inward.", hi="Ends swap, andar jao.", title=f"word a[{st}..{i-1}]"))
            l += 1; r -= 1
        st = i + 1
o.append(step(A, name="a", vars={"answer": "".join(A)}, final=True, en="rM gniD.", hi="rM gniD."))
b = [step(list("Mr Ding"), name="s", ok=[0, 1, 3, 4, 5, 6], check="split → [Mr, Ding]", en="Split on spaces.", hi="Spaces pe split.", title="split"),
     step(list("rM gniD"), name="joined", check="reverse each → [rM, gniD] → join", en="Reverse copies and join.", hi="Ulti copies aur join.", title="reverse + join"),
     step(list("rM gniD"), name="joined", vars={"answer": "rM gniD"}, final=True, en="Done.", hi="Ho gaya.")]
I = 's = "Mr Ding"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
