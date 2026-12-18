from dryhelp import step
P = [7, 1, 5, 3, 6, 4]
b = []; best = 0
for i in [1]:
    for j in range(i + 1, 6):
        old = best; best = max(best, P[j] - P[i])
        b.append(step(P, name="prices", ptr={"buy": i, "sell": j}, hl=[i, j], vars={"profit": P[j] - P[i], "best": best}, changed=["best"] if best != old else None, check=f"{P[j]} - {P[i]} = {P[j]-P[i]}", en="Buy day 1 with each later day.", hi="Din 1 pe buy, baad ke har din se.", title=f"i={i}, j={j}"))
b.append(step(P, name="prices", ok=[1, 4], vars={"answer": 5}, final=True, en="Over all pairs the best is 6 − 1 = 5 (only buy day 1 shown).", hi="Saare pairs me best 6 − 1 = 5 (sirf buy din 1 dikhaya)."))
o = [step(P, name="prices", ptr={"i": 0}, hl=[0], vars={"mini": 7, "best": 0}, en="Start: mini = 7.", hi="Shuru: mini = 7.", title="day 0")]; mini = 7; best = 0
for i in range(1, 6):
    old = best; best = max(best, P[i] - mini); m_old = mini; mini = min(mini, P[i])
    o.append(step(P, name="prices", ptr={"i": i}, hl=[i], vars={"mini": mini, "best": best}, changed=(["best"] if best != old else []) + (["mini"] if mini != m_old else []), check=f"sell: {P[i]} - {m_old} = {P[i]-m_old}", en=(f"New best profit {best}." if best != old else "Not better.") + (f" New cheapest day: {mini}." if mini != m_old else ""), hi=(f"Naya best {best}." if best != old else "Behtar nahi.") + (f" Naya sasta din: {mini}." if mini != m_old else ""), title=f"day {i}"))
o.append(step(P, name="prices", ok=[1, 4], vars={"answer": best}, final=True, en="Return 5.", hi="5 return."))
DRY = {"brute": {"input": "prices = [7, 1, 5, 3, 6, 4]", "steps": b}, "optimal": {"input": "prices = [7, 1, 5, 3, 6, 4]", "steps": o}}
