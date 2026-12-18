from dryhelp import step
A = [-1, 0, 1, 2, -1, -4]
b = [step(A, hl=[0, 1, 2], check="-1 + 0 + 1 = 0 ✅ → add [-1, 0, 1]", en="Found a triplet; sort and store.", hi="Triplet mila; sort karke store.", title="i=0,j=1,k=2"),
     step(A, hl=[0, 3, 4], check="-1 + 2 + (-1) = 0 ✅ → add [-1, -1, 2]", en="Another one.", hi="Ek aur.", title="i=0,j=3,k=4"),
     step(A, hl=[1, 2, 4], check="0 + 1 + (-1) = 0 → [-1, 0, 1] already in set", en="Duplicate — the set ignores it.", hi="Duplicate — set ignore karta hai.", title="i=1,j=2,k=4"),
     step(A, vars={"answer": "[[-1,-1,2],[-1,0,1]]"}, final=True, en="All 20 triples checked.", hi="Saare 20 triples check.")]
h = []
seen = set(); i = 0
for j in range(1, 6):
    third = -(A[0] + A[j]); hit = third in seen
    h.append(step(A, ptr={"i": 0, "j": j}, hl=[0, j], vars={"third": third, "seen": str(sorted(seen))}, check=f"third = -({A[0]} + {A[j]}) = {third} " + ("in seen ✅" if hit else "not in seen"), en=("Triplet found." if hit else f"Store {A[j]} in seen."), hi=("Triplet mila." if hit else f"{A[j]} seen me daalo."), title=f"i=0, j={j}"))
    seen.add(A[j])
h.append(step(A, vars={"answer": "[[-1,-1,2],[-1,0,1]]"}, final=True, en="Repeating for every i gives both triplets (i = 0 shown).", hi="Har i pe repeat karne se dono triplets (i = 0 dikhaya)."))
a = sorted(A); n = 6; o = []; ans = []
for i in range(n):
    if i > 0 and a[i] == a[i - 1]:
        o.append(step(a, name="sorted", ptr={"i": i}, hl=[i], check=f"a[{i}] == a[{i-1}] → skip", en="Same first value as before.", hi="Pehle jaisa first value.", title=f"i = {i}")); continue
    j, k = i + 1, n - 1
    while j < k:
        sm = a[i] + a[j] + a[k]
        if sm < 0: o.append(step(a, name="sorted", ptr={"i": i, "j": j, "k": k}, hl=[i, j, k], check=f"{a[i]}+{a[j]}+{a[k]} = {sm} < 0 → j++", en="Too small.", hi="Chhota.", title=f"i={i}")); j += 1
        elif sm > 0: o.append(step(a, name="sorted", ptr={"i": i, "j": j, "k": k}, hl=[i, j, k], check=f"{a[i]}+{a[j]}+{a[k]} = {sm} > 0 → k--", en="Too big.", hi="Bada.", title=f"i={i}")); k -= 1
        else:
            ans.append([a[i], a[j], a[k]])
            o.append(step(a, name="sorted", ptr={"i": i, "j": j, "k": k}, hl=[i, j, k], vars={"ans": str(ans)}, changed=["ans"], check=f"sum = 0 ✅ record", en="Record, move both, skip duplicates.", hi="Record, dono aage, duplicates skip.", title=f"i={i}"))
            j += 1; k -= 1
            while j < k and a[j] == a[j - 1]: j += 1
            while j < k and a[k] == a[k + 1]: k -= 1
o.append(step(a, name="sorted", vars={"answer": str(ans)}, final=True, en="Done.", hi="Ho gaya."))
I = "nums = [-1, 0, 1, 2, -1, -4]"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": h}, "optimal": {"input": I, "steps": o}}
