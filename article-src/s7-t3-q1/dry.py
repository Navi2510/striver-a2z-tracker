from dryhelp import rec, arr
S = "aab"
o = []; out = []
def pal(x): return x == x[::-1]
def go(start, cur, st):
    if start == 3:
        out.append("|".join(cur)); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], check="start == 3 → save " + "|".join(cur), en="Full partition.", hi="Full partition.", title="|".join(cur))); return
    for end in range(start, 3):
        piece = S[start:end + 1]
        if pal(piece): go(end + 1, cur + [piece], st + [f'"{piece}"'])
        else: o.append(rec(st or ["root"], extra=[arr(list(S), "s", hl=list(range(start, end + 1)))], out=list(out) or None, outname="ans", check=f'"{piece}" is not a palindrome', en="Can't cut here.", hi="Yahan cut nahi.", title=f'"{piece}" ✂'))
go(0, [], [])
o.append(rec([], out=out, outname="ans", final=True, en="a|a|b and aa|b.", hi="a|a|b aur aa|b."))
DRY = {"optimal": {"input": 's = "aab"', "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

s = "aab"; ans = []
t = RT("node = last piece cut; label = partition so far")
def pal(x): return x == x[::-1]
def go(start, cur, edge):
    t.call(cur[-1] if cur else "·", edge=edge, lab="|".join(cur) if cur else "")
    if start == len(s):
        ans.append("|".join(cur))
        t.snap(f"start = {start} == n → save {'|'.join(cur)}", en="Whole string cut.", hi="Poori string kat gayi.", title="save", arrays=[lst(list(s), "s"), lst(ans, "ans", ok=[len(ans) - 1])], vars={"start": start})
        t.ret("✓"); return
    for end in range(start, len(s)):
        piece = s[start:end + 1]
        if pal(piece):
            t.snap(f"start = {start}, end = {end}: '{piece}' is a palindrome → cut, call start = {end + 1}", en="Cut a palindrome piece.", hi="Palindrome piece kaato.", title=f"cut {piece}", arrays=[lst(list(s), "s", ptr={"start": start, "end": end}, hl=list(range(start, end + 1))), lst(ans, "ans")], vars={"start": start, "end": end})
            go(end + 1, cur + [piece], piece)
        else:
            t.snap(f"start = {start}, end = {end}: '{piece}' not a palindrome → skip", en="Not allowed.", hi="Allowed nahi.", title=f"no {piece}", arrays=[lst(list(s), "s", ptr={"start": start, "end": end}, hl=list(range(start, end + 1))), lst(ans, "ans")], vars={"start": start, "end": end})
    t.ret()
go(0, [], None)
t.snap("two partitions", en="a|a|b and aa|b.", hi="a|a|b aur aa|b.", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": 's = "aab"', "steps": t.steps()}
