from dryhelp import step, arr, rec
S = list("  -123x")
it = [step(arrays=[arr(S, "s", ptr={"i": 2}, dim=[0, 1])], vars={"sign": -1}, check="skip 2 spaces, read '-'", en="Spaces and sign.", hi="Spaces aur sign.", title="prefix")]
num = 0
for k, i in enumerate([3, 4, 5]):
    num = num * 10 + int(S[i])
    it.append(step(arrays=[arr(S, "s", ptr={"i": i}, ok=list(range(3, i + 1)))], vars={"num": num}, changed=["num"], check=f"num = {num // 10} * 10 + {S[i]} = {num}", en="Append the digit.", hi="Digit jodo.", title=f"digit {S[i]}"))
it.append(step(arrays=[arr(S, "s", ptr={"i": 6}, hl=[6])], vars={"answer": -123}, final=True, check="'x' is not a digit → stop", en="−1 × 123 = −123", hi="−1 × 123 = −123"))
r = [rec(["h(i=3,num=0)"], extra=[arr(S, "s", ptr={"i": 3})], check="'1' → num = 1", en="First digit.", hi="Pehla digit.", title="call 1"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)"], extra=[arr(S, "s", ptr={"i": 4})], check="'2' → num = 12", en="num is passed down.", hi="num neeche pass hota.", title="call 2"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)", "h(i=5,num=12)"], extra=[arr(S, "s", ptr={"i": 5})], check="'3' → num = 123", en="Next digit.", hi="Agla digit.", title="call 3"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)", "h(i=5,num=12)", "h(i=6,num=123)"], extra=[arr(S, "s", ptr={"i": 6}, hl=[6])], check="'x' → base case → return -123", en="Base case.", hi="Base case.", title="base"),
     rec([], vars={"answer": -123}, final=True, en="−123 is returned up through every call.", hi="−123 har call se upar return hota.")]
DRY = {"brute": {"input": 's = "  -123x"', "steps": it}, "optimal": {"input": 's = "  -123x"', "steps": r}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

s = "  -123x"; i0 = 5; sign = -1
t = RT("helper(i, num) calls; label = num / return value")
def h(i, num):
    t.call(f"i{i}", lab=f"num {num}")
    ch = s[i] if i < len(s) else "end"
    if i == len(s) or not s[i].isdigit():
        t.snap(f"helper(i={i}, num={num}): s[{i}] = {ch!r} is not a digit → base case, return sign·num = {sign * num}", en="Base case: stop at the first non-digit.", hi="Base case: pehle non-digit pe ruko.", title=f"base i={i}",
               arrays=[lst(list(s), "s", ptr={"i": i}, hl=[i] if i < len(s) else None)], vars={"i": i, "num": num, "sign": sign})
        t.ret(f"ret {sign * num}"); return sign * num
    nn = num * 10 + int(s[i])
    t.snap(f"helper(i={i}, num={num}): digit {s[i]} → num = {num}·10 + {s[i]} = {nn}, call helper({i + 1}, {nn})", en="Add one digit, recurse on the next index.", hi="Ek digit jodo, agle index pe recursion.", title=f"digit {s[i]}",
           arrays=[lst(list(s), "s", ptr={"i": i}, hl=[i])], vars={"i": i, "num": num, "sign": sign, "new num": nn})
    r = h(i + 1, nn)
    t.label(f"ret {r}")
    t.snap(f"back in helper(i={i}): child returned {r} → return {r}", en="The answer passes up unchanged.", hi="Answer bina badle upar jaata.", title=f"return {r}",
           arrays=[lst(list(s), "s", ptr={"i": i})], vars={"i": i, "num": num, "return": r})
    t.ret(f"ret {r}"); return r
t.snap("spaces skipped (i = 2), sign '-' read (sign = −1, i = 3), now call helper(3, 0)", en="Pre-processing before the recursion.", hi="Recursion se pehle tayaari.", title="setup", arrays=[lst(list(s), "s", ptr={"i": 3})], vars={"i": 3, "sign": -1}, cur=None)
res = h(3, 0)
t.snap("helper(3, 0) returned −123", en="Answer −123.", hi="Answer −123.", final=True, vars={"answer": res}, cur=None)
DRY["optimal"] = {"input": 's = "  -123x"', "steps": t.steps()}
