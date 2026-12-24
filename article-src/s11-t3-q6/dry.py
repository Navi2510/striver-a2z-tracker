from dryhelp import step, arr
N = [1, 1, 1, 2, 2, 3]; K = 2
cnt = {1: 3, 2: 2, 3: 1}
b = [step(vars={"count": "1→3, 2→2, 3→1"}, en="Count.", hi="Gino.", title="count"), step(arrays=[arr([1, 2, 3], "by count desc", ok=[0, 1])], en="Take first 2.", hi="Pehle 2.", title="sort"), step(vars={"answer": "[1, 2]"}, final=True, en="Done.", hi="Done.")]
bt = [step(vars={"count": "1→3, 2→2, 3→1"}, en="Count.", hi="Gino.", title="count"),
      step(arrays=[arr(["(3,1)"], "heap (count,val)")], check="push (3,1)", en="Size 1.", hi="Size 1.", title="v = 1"),
      step(arrays=[arr(["(2,2)", "(3,1)"], "heap (count,val)", hl=[0])], check="push (2,2)", en="Size 2.", hi="Size 2.", title="v = 2"),
      step(arrays=[arr(["(2,2)", "(3,1)"], "heap (count,val)")], check="push (1,3) → size 3 > 2 → pop (1,3)", en="Least frequent leaves.", hi="Sabse kam frequent nikla.", title="v = 3"),
      step(vars={"answer": "[2, 1]"}, final=True, en="Any order.", hi="Koi bhi order.")]
o = [step(vars={"count": "1→3, 2→2, 3→1"}, en="Count.", hi="Gino.", title="count"),
     step(arrays=[arr(["-", "3", "2", "1", "-", "-", "-"], "bucket[c]", hl=[1, 2, 3])], check="bucket[3] = [1], bucket[2] = [2], bucket[1] = [3]", en="Index by count.", hi="Count se index.", title="buckets"),
     step(arrays=[arr(["-", "3", "2", "1", "-", "-", "-"], "bucket[c]", ok=[3, 2])], check="c = 6..4 empty, c = 3 → 1, c = 2 → 2 → k reached", en="Walk from high counts.", hi="Bade counts se chalo.", title="collect"),
     step(vars={"answer": "[1, 2]"}, final=True, en="O(n).", hi="O(n).")]
DRY = {"brute": {"input": "nums = [1, 1, 1, 2, 2, 3], k = 2", "steps": b}, "better": {"input": "nums = [1, 1, 1, 2, 2, 3], k = 2", "steps": bt}, "optimal": {"input": "nums = [1, 1, 1, 2, 2, 3], k = 2", "steps": o}}
