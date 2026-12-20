from dryhelp import step, arr
S = list("abcdebdde")
o = [step(arrays=[arr(S, "s1", ok=[1, 3, 4])], check="forward from 0: b(1) d(3) e(4) → end = 4", en="Forward match.", hi="Forward match.", title="forward 1"),
     step(arrays=[arr(S, "s1", ok=[1, 2, 3, 4])], vars={"best": "bcde"}, check="backward from 4: e(4) d(3) b(1) → start 1 → \"bcde\"", en="Tightest for end 4.", hi="End 4 ke liye sabse tight.", title="backward 1"),
     step(arrays=[arr(S, "s1", ok=[5, 7, 8])], check="restart at 2: b(5) d(6) e(8) → end = 8", en="Forward again.", hi="Phir forward.", title="forward 2"),
     step(arrays=[arr(S, "s1", ok=[5, 6, 7, 8])], vars={"best": "bcde"}, check="backward: e(8) d(7) b(5) → \"bdde\" (4) — not shorter", en="Tie → keep leftmost.", hi="Tie → leftmost rakho.", title="backward 2"),
     step(vars={"answer": "bcde"}, final=True, en='"bcde".', hi='"bcde".')]
b = [step(arrays=[arr(S, "s1", ok=[1, 2, 3, 4])], check="start 1 (b): match ends at 4 → \"bcde\"", en="Start 1.", hi="Start 1.", title="i = 1"), step(arrays=[arr(S, "s1", ok=[5, 6, 7, 8])], check="start 5 (b): ends at 8 → \"bdde\" (same length, later)", en="Start 5.", hi="Start 5.", title="i = 5"), step(vars={"answer": "bcde"}, final=True, en='"bcde".', hi='"bcde".')]
DRY = {"brute": {"input": 's1 = "abcdebdde", s2 = "bde"', "steps": b}, "optimal": {"input": 's1 = "abcdebdde", s2 = "bde"', "steps": o}}
