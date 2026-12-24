from dryhelp import step, arr
o = [step(arrays=[arr([6.0, 5.0, 4.0], "val/wt (sorted)")], check="A 60/10, B 100/20, C 120/30", en="Sort by ratio.", hi="Ratio se sort.", title="sort"),
     step(arrays=[arr([6.0, 5.0, 4.0], "val/wt", ok=[0])], vars={"W": 40, "total": 60}, check="A: 10 ≤ 50 → take all", en="Whole item.", hi="Poora item.", title="A"),
     step(arrays=[arr([6.0, 5.0, 4.0], "val/wt", ok=[0, 1])], vars={"W": 20, "total": 160}, check="B: 20 ≤ 40 → take all", en="Whole item.", hi="Poora item.", title="B"),
     step(arrays=[arr([6.0, 5.0, 4.0], "val/wt", ok=[0, 1], hl=[2])], vars={"W": 0, "total": 240}, check="C: 30 > 20 → take 4 · 20 = 80", en="Fraction fills the bag.", hi="Hissa bag bharta.", title="C"),
     step(vars={"answer": 240.0}, final=True, en="240.", hi="240.")]
DRY = {"brute": {"input": "val = [60, 100, 120], wt = [10, 20, 30], W = 50", "steps": [dict(x) for x in o[1:]]}, "optimal": {"input": "val = [60, 100, 120], wt = [10, 20, 30], W = 50", "steps": o}}
