from dryhelp import step, arr
A = [1, 3, 4, 2]
o = []; st = []; nge = {}
for i in range(3, -1, -1):
    x = A[i]; popped = []
    while st and st[-1] <= x: popped.append(st.pop())
    nge[x] = st[-1] if st else -1
    o.append(step(arrays=[arr(A, "nums2", ptr={"i": i}, hl=[i]), arr(st + [x], "stack (after push)")], vars={f"nge[{x}]": nge[x]}, check=(f"pop {popped}; " if popped else "") + f"nge = {nge[x]}", en="Pop useless, read top, push.", hi="Bekaar pop, top padho, push.", title=f"x = {x}"))
    st.append(x)
o.append(step(arrays=[arr([nge[4], nge[1], nge[2]], "answer for [4, 1, 2]")], final=True, en="[-1, 3, -1]", hi="[-1, 3, -1]"))
b = [step(arrays=[arr(A, "nums2", ptr={"j": 0}, hl=[1])], check="x = 1 at j = 0 → 3 > 1", en="First bigger to the right.", hi="Right me pehla bada.", title="x = 1"),
     step(arrays=[arr(A, "nums2", ptr={"j": 2}, dim=[3])], check="x = 4 at j = 2 → 2 not bigger → −1", en="None.", hi="Koi nahi.", title="x = 4"),
     step(vars={"answer": "[-1, 3, -1]"}, final=True, en="Scans repeat work.", hi="Scans kaam repeat karte.")]
DRY = {"brute": {"input": "nums1 = [4, 1, 2], nums2 = [1, 3, 4, 2]", "steps": b}, "optimal": {"input": "nums1 = [4, 1, 2], nums2 = [1, 3, 4, 2]", "steps": o}}
