from dryhelp import step, arr
S = list("tree")
o = [step(arrays=[arr(S, "s")], vars={"t": 1, "r": 1, "e": 2}, check="count each char", en="Frequency count.", hi="Frequency count.", title="count"),
     step(arrays=[arr(["—", "r,t", "e", "—", "—"], "bucket[f]", hl=[1, 2])], check="bucket[2] = [e], bucket[1] = [r, t]", en="Index = frequency.", hi="Index = frequency.", title="fill buckets"),
     step(arrays=[arr(["—", "r,t", "e", "—", "—"], "bucket[f]", ok=[2]), arr(list("ee"), "ans")], check="f = 2: write e twice", en="Highest frequency first.", hi="Sabse badi frequency pehle.", title="f = 2"),
     step(arrays=[arr(["—", "r,t", "e", "—", "—"], "bucket[f]", ok=[1]), arr(list("eert"), "ans")], check="f = 1: write r, t", en="Then frequency 1.", hi="Phir frequency 1.", title="f = 1"),
     step(arrays=[arr(list("eert"), "ans")], vars={"answer": "eert"}, final=True, en="Done.", hi="Ho gaya.")]
b = [step(arrays=[arr(S, "s")], vars={"freq": "{t:1, r:1, e:2}"}, en="Count with a map.", hi="Map se gino.", title="count"),
     step(arrays=[arr(["e", "t", "r"], "sorted chars")], check="sorted by freq desc: e(2), t(1), r(1)", en="Sort distinct chars.", hi="Distinct chars sort.", title="sort"),
     step(arrays=[arr(list("eetr"), "ans")], vars={"answer": "eetr"}, final=True, en="Expand (tie order may differ).", hi="Expand (tie order alag ho sakta).")]
I = 's = "tree"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
