from dryhelp import step, arr
IV = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]; s, e = 4, 8
L = [f"[{a},{b}]" for a, b in IV]
o = [step(arrays=[arr(L, "intervals", ok=[0])], vars={"s": 4, "e": 8}, check="[1,2]: 2 < 4 → before, copy", en="Phase 1.", hi="Phase 1.", title="before"),
     step(arrays=[arr(L, "intervals", hl=[1])], vars={"s": 3, "e": 8}, check="[3,5]: 3 ≤ 8 → merge", en="Phase 2.", hi="Phase 2.", title="merge [3,5]"),
     step(arrays=[arr(L, "intervals", hl=[1, 2])], vars={"s": 3, "e": 8}, check="[6,7]: 6 ≤ 8 → merge", en="Phase 2.", hi="Phase 2.", title="merge [6,7]"),
     step(arrays=[arr(L, "intervals", hl=[1, 2, 3])], vars={"s": 3, "e": 10}, check="[8,10]: 8 ≤ 8 → merge", en="Phase 2.", hi="Phase 2.", title="merge [8,10]"),
     step(arrays=[arr(L, "intervals", ok=[4])], check="[12,16]: 12 > 10 → add [3,10], then copy", en="Phase 3.", hi="Phase 3.", title="after"),
     step(vars={"answer": "[[1,2],[3,10],[12,16]]"}, final=True, en="Done.", hi="Done.")]
b = [step(arrays=[arr(["[1,2]", "[3,5]", "[4,8]", "[6,7]", "[8,10]", "[12,16]"], "appended + sorted", hl=[2])], en="Add and sort.", hi="Add aur sort.", title="sort"),
     step(arrays=[arr(["[1,2]", "[3,10]", "[12,16]"], "merged", ok=[0, 1, 2])], check="[3,5]+[4,8]+[6,7]+[8,10] → [3,10]", en="Merge pass.", hi="Merge pass.", title="merge"),
     step(vars={"answer": "[[1,2],[3,10],[12,16]]"}, final=True, en="Same.", hi="Same.")]
DRY = {"brute": {"input": "intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]", "steps": b}, "optimal": {"input": "intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]", "steps": o}}
