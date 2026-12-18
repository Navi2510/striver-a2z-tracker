from dryhelp import step
a = [2, 1, 5, 4, 3, 0, 0]; n = 7
b = [step([1, 2, 3], name="nums", en="All perms of [1,2,3] sorted: 123, 132, 213, 231, 312, 321.", hi="[1,2,3] ki sorted perms: 123, 132, 213, 231, 312, 321.", title="list"),
     step([1, 3, 2], name="nums", ok=[0, 1, 2], final=True, check="current 123 → next 132", en="Pick the one after the current.", hi="Current ke baad wali lo.")]
o = []
ind = next(i for i in range(n - 2, -1, -1) if a[i] < a[i + 1])
o.append(step(a, ptr={"ind": ind}, hl=[ind], ok=list(range(ind + 1, n)), check=f"from right: {a[ind]} < {a[ind+1]} → ind = {ind}", en="Suffix after ind is descending; ind is the break point.", hi="ind ke baad suffix descending; ind break point.", title="1. break point"))
j = next(j for j in range(n - 1, ind, -1) if a[j] > a[ind])
o.append(step(a, ptr={"ind": ind, "j": j}, hl=[ind, j], check=f"first from right > {a[ind]} is {a[j]}", en="This is the smallest bigger value in the suffix.", hi="Suffix me ye sabse chhota bada value.", title="2. find swap"))
a[ind], a[j] = a[j], a[ind]
o.append(step(a, ptr={"ind": ind, "j": j}, hl=[ind, j], check=f"swap → {a}", en="Swapped.", hi="Swap ho gaya.", title="2. swap"))
a[ind + 1:] = a[ind + 1:][::-1]
o.append(step(a, hl=list(range(ind + 1, n)), check=f"reverse nums[{ind+1}..{n-1}]", en="Tail becomes ascending (smallest).", hi="Tail ascending (sabse chhoti).", title="3. reverse"))
o.append(step(a, ok=list(range(n)), final=True, en=f"Next permutation {a}.", hi=f"Agli permutation {a}."))
DRY = {"brute": {"input": "nums = [1, 2, 3]", "steps": b}, "optimal": {"input": "nums = [2, 1, 5, 4, 3, 0, 0]", "steps": o}}
