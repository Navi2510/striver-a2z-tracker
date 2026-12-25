from dryhelp import rec, arr
A = [1, 2, 2]
o = []; out = []
def go(start, cur, st):
    out.append(str(cur).replace(" ", ""))
    o.append(rec(st or ["root"], out=out[-4:], outname="latest", outok=[len(out[-4:]) - 1], check=f"add {cur}", en="Every call is a subset.", hi="Har call ek subset.", title=str(cur).replace(" ", "")))
    for i in range(start, 3):
        if i > start and A[i] == A[i - 1]:
            o.append(rec(st or ["root"], extra=[arr(A, "sorted", hl=[i])], check=f"i={i}: 2 already tried here → skip", en="Skip the duplicate.", hi="Duplicate skip.", title="skip")); continue
        go(i + 1, cur + [A[i]], st + [f"add {A[i]}"])
go(0, [], [])
o.append(rec([], out=out, outname="ans", final=True, en="6 unique subsets.", hi="6 unique subsets."))
from dryhelp import step
b = [step(arrays=[arr(["[]", "[1]", "[1,2]", "[1,2,2]", "[2]", "[2,2]"], "set")], check="8 leaves: [1,2] and [2] generated twice", en="The set keeps one of each.", hi="Set har ek ka ek rakhta.", title="8 → 6"),
     step(arrays=[arr(["[]", "[1]", "[1,2]", "[1,2,2]", "[2]", "[2,2]"], "ans")], final=True, en="6 unique subsets.", hi="6 unique subsets.")]
DRY = {"brute": {"input": "nums = [1, 2, 2]", "steps": b}, "optimal": {"input": "nums = [1, 2, 2]", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

nums = [1, 2, 2]; ans = []
t = RT("node = index i; label = current subset; +x = pick, ✗ = skip")
def go(i, cur, edge):
    t.call(f"{i}", edge=edge, lab="{" + ",".join(map(str, cur)) + "}")
    if i == len(nums):
        ans.append(S(cur))
        t.snap(f"i = {i} == n → save {S(cur)}", en="Leaf.", hi="Leaf.", title=S(cur), arrays=[lst(cur, "cur"), lst(ans, "ans", ok=[len(ans) - 1])], vars={"i": i})
        t.ret(); return
    t.snap(f"i = {i}: pick nums[{i}] = {nums[i]}", en="Pick.", hi="Pick.", title=f"pick {nums[i]}", arrays=[lst(cur, "cur"), lst(ans, "ans")], vars={"i": i, "nums[i]": nums[i]})
    go(i + 1, cur + [nums[i]], f"+{nums[i]}")
    t.snap(f"back at i = {i}: remove {nums[i]}, skip it", en="Undo, then skip.", hi="Undo, phir skip.", title=f"skip {nums[i]}", arrays=[lst(cur, "cur"), lst(ans, "ans")], vars={"i": i, "nums[i]": nums[i]})
    go(i + 1, cur, "✗")
    t.ret()
go(0, [], None)
t.snap("all subsets", en=f"{len(ans)} subsets.", hi=f"{len(ans)} subsets.", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["brute"] = {"input": "nums = [1, 2, 2] (set removes duplicates)", "steps": t.steps()}

ans = []; nums = [1, 2, 2]
t = RT("loop version: node = subset so far; every node is an answer")
def go2(start, cur, edge):
    t.call("".join(map(str, cur)) or "·", edge=edge)
    ans.append(S(cur))
    t.snap(f"solve(start = {start}): add {S(cur)} to ans", en="Every node is a subset.", hi="Har node ek subset.", title=f"add {S(cur)}", arrays=[lst(nums, "nums", ptr={"start": start} if start < 3 else None), lst(ans, "ans", ok=[len(ans) - 1])], vars={"start": start})
    for i in range(start, 3):
        if i > start and nums[i] == nums[i - 1]:
            t.snap(f"i = {i}: nums[{i}] = nums[{i - 1}] = {nums[i]} at the same level → skip", en="Duplicate skip.", hi="Duplicate skip.", title=f"skip i={i}", arrays=[lst(nums, "nums", ptr={"start": start, "i": i}, hl=[i]), lst(ans, "ans")], vars={"start": start, "i": i})
            continue
        go2(i + 1, cur + [nums[i]], f"+{nums[i]}")
    t.ret()
go2(0, [], None)
t.snap("6 unique subsets, no set needed", en="Done.", hi="Done.", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": "nums = [1, 2, 2]", "steps": t.steps()}
