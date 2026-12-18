from dryhelp import step
a = [-2, -1, 0, 0, 1, 2]; n = 6; o = []; ans = []
for i in range(n):
    if i > 0 and a[i] == a[i-1]: continue
    for j in range(i+1, n):
        if j > i+1 and a[j] == a[j-1]: continue
        k, l = j+1, n-1
        while k < l:
            s = a[i]+a[j]+a[k]+a[l]
            if s == 0:
                ans.append([a[i],a[j],a[k],a[l]])
                o.append(step(a, name="sorted", ptr={"i": i, "j": j, "k": k, "l": l}, hl=[i,j,k,l], vars={"ans": str(ans)}, changed=["ans"], check=f"{a[i]}+{a[j]}+{a[k]}+{a[l]} = 0 ✅", en="Record.", hi="Record.", title=f"i={i}, j={j}"))
                k += 1; l -= 1
                while k < l and a[k] == a[k-1]: k += 1
                while k < l and a[l] == a[l+1]: l -= 1
            elif s < 0: k += 1
            else: l -= 1
o.append(step(a, name="sorted", vars={"answer": str(ans)}, final=True, en="Only the matches are shown; other pointer moves follow the < / > rule.", hi="Sirf matches dikhaye; baaki pointer moves < / > rule se."))
b = [step([1, 0, -1, 0, -2, 2], hl=[0, 1, 2, 3], check="1+0+(-1)+0 = 0 ✅ → add sorted [-1,0,0,1]", en="Every 4-index combination is tried (15 here).", hi="Har 4-index combination try (yahan 15).", title="example hit"),
     step([1, 0, -1, 0, -2, 2], vars={"answer": str(ans)}, final=True, en="Set removes duplicates.", hi="Set duplicates hatata hai.")]
I = "nums = [1, 0, -1, 0, -2, 2], target = 0"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
