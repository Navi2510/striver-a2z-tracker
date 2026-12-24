from dryhelp import step, arr
B_ = [5, 5, 5, 10, 20]; o = []; f = t = 0
for i, b in enumerate(B_):
    if b == 5: f += 1; m = "keep it"
    elif b == 10: f -= 1; t += 1; m = "give one 5"
    else: t -= 1; f -= 1; m = "give 10 + 5"
    o.append(step(arrays=[arr(B_, "bills", hl=[i])], vars={"five": f, "ten": t}, check=f"₹{b} → {m}", en="Update counters.", hi="Counters update.", title=f"₹{b}"))
o.append(step(vars={"answer": "true"}, final=True, en="Everyone served.", hi="Sab ko change mila."))
b = [step(arrays=[arr([5, 5, 5], "drawer")], check="three ₹5 kept", en="No change needed.", hi="Change nahi chahiye.", title="first 3"),
     step(arrays=[arr([10, 5, 5], "drawer")], check="₹10 → change 5 → give one 5", en="Drawer sorted desc.", hi="Drawer desc sort.", title="₹10"),
     step(arrays=[arr([20, 5], "drawer")], check="₹20 → change 15 → give 10, then 5", en="Biggest that fits first.", hi="Jo fit ho sabse bada pehle.", title="₹20"),
     step(vars={"answer": "true"}, final=True, en="Same.", hi="Same.")]
DRY = {"brute": {"input": "bills = [5, 5, 5, 10, 20]", "steps": b}, "optimal": {"input": "bills = [5, 5, 5, 10, 20]", "steps": o}}
