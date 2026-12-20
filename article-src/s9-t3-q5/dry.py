from dryhelp import step, arr
H = [4, 2, 0, 3, 2, 5]
b = [step(arrays=[arr(H, "height", ptr={"i": i}), arr([[4, 4, 4, 4, 4, 5][i]], "leftMax"), arr([5], "rightMax")], vars={"water[i]": min([4, 4, 4, 4, 4, 5][i], 5) - H[i]}, check=f"min({[4, 4, 4, 4, 4, 5][i]}, 5) − {H[i]}", en="Per bar.", hi="Har bar.", title=f"i = {i}") for i in range(6)]
b.append(step(vars={"answer": 9}, final=True, en="0+2+4+1+2+0 = 9", hi="0+2+4+1+2+0 = 9"))
bt = [step(arrays=[arr(H, "height"), arr([4, 4, 4, 4, 4, 5], "prefixMax"), arr([5, 5, 5, 5, 5, 5], "suffixMax"), arr([0, 2, 4, 1, 2, 0], "water", ok=[1, 2, 3, 4])], vars={"answer": 9}, final=True, check="min(prefixMax, suffixMax) − height", en="Three passes.", hi="Teen passes.")]
o = []; l, r, lm, rm, w = 0, 5, 0, 0, 0
while l < r:
    if H[l] <= H[r]:
        if H[l] >= lm: lm = H[l]; msg = f"h[l]={H[l]} ≤ h[r] → leftMax = {lm}"
        else: w += lm - H[l]; msg = f"h[l]={H[l]} → water += {lm} − {H[l]}"
        p = l; l += 1
    else:
        if H[r] >= rm: rm = H[r]; msg = f"rightMax = {rm}"
        else: w += rm - H[r]; msg = f"water += {rm} − {H[r]}"
        p = r; r -= 1
    o.append(step(arrays=[arr(H, "height", ptr={"l": l, "r": r} if l != r else {"l,r": l}, hl=[p])], vars={"leftMax": lm, "rightMax": rm, "water": w}, changed=["water"], check=msg, en="Move the shorter side.", hi="Chhoti side move.", title=f"bar {p}"))
o.append(step(vars={"answer": w}, final=True, en="9 units, O(1) space.", hi="9 units, O(1) space."))
DRY = {"brute": {"input": "[4,2,0,3,2,5]", "steps": b}, "better": {"input": "[4,2,0,3,2,5]", "steps": bt}, "optimal": {"input": "[4,2,0,3,2,5]", "steps": o}}
