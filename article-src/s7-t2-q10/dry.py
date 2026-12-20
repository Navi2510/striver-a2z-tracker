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
