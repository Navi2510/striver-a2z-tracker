from dryhelp import step, arr, rec
b = []; ok = []
for m in range(8):
    s = format(m, "03b"); good = "11" not in s
    if good: ok.append(s)
    b.append(step(arrays=[arr(list(s), "string", ok=[0, 1, 2] if good else None, hl=None if good else [i for i in range(2) if s[i:i+2] == "11"] + [i + 1 for i in range(2) if s[i:i+2] == "11"]), arr(ok or ["∅"], "ans")], check=f"mask {m} → {s} " + ("✅" if good else "has 11 ❌"), en="Keep." if good else "Drop.", hi="Rakho." if good else "Hatao.", title=s))
b.append(step(arrays=[arr(ok, "ans")], final=True, en="5 valid strings.", hi="5 valid strings."))
o = []; out = []
def go(cur, st):
    if len(cur) == 3:
        out.append(cur); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], check=f'"{cur}" complete → add', en="Length 3: record.", hi="Length 3: record.", title=cur)); return
    for ch in "01":
        if ch == "1" and cur and cur[-1] == "1":
            o.append(rec(st, out=list(out) or None, outname="ans", check=f'"{cur}" ends in 1 → skip 1', en="Pruned: no 1 after 1.", hi="Prune: 1 ke baad 1 nahi.", title=f"{cur}+1 ✂")); continue
        go(cur + ch, st + [f'"{cur + ch}"'])
go("", [])
o.append(rec([], out=out, outname="ans", final=True, en="000 001 010 100 101", hi="000 001 010 100 101"))
DRY = {"brute": {"input": "n = 3", "steps": b}, "optimal": {"input": "n = 3", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

n = 3; ans = []
t = RT("node = string built so far; +0 / +1 = appended character")
def go(cur, edge):
    t.call(cur or "·", edge=edge)
    if len(cur) == n:
        ans.append(cur)
        t.snap(f"len = {n} → save {cur}", en="Leaf: one valid string.", hi="Leaf: ek valid string.", title=f"save {cur}", arrays=[lst(list(cur), "cur"), lst(ans, "ans", ok=[len(ans) - 1])], vars={"len": len(cur)})
        t.ret("✓"); return
    t.snap(f"cur = {cur or '∅'}: append '0' (always allowed)", en="Choice 1: add 0.", hi="Choice 1: 0 jodo.", title=f"{cur or '·'} +0", arrays=[lst(list(cur), "cur"), lst(ans, "ans")], vars={"len": len(cur), "last": cur[-1] if cur else "none"})
    go(cur + "0", "+0")
    if not cur or cur[-1] == "0":
        t.snap(f"back at {cur or '∅'}: last char is {cur[-1] if cur else 'none'} → '1' allowed", en="Choice 2: add 1 (no '11').", hi="Choice 2: 1 jodo ('11' nahi).", title=f"{cur or '·'} +1", arrays=[lst(list(cur), "cur"), lst(ans, "ans")], vars={"len": len(cur), "last": cur[-1] if cur else "none"})
        go(cur + "1", "+1")
    else:
        t.snap(f"back at {cur}: last char is 1 → '1' NOT allowed (would make 11)", en="Prune.", hi="Prune.", title=f"{cur} no 1", arrays=[lst(list(cur), "cur"), lst(ans, "ans")], vars={"len": len(cur), "last": "1"})
    t.ret()
go("", None)
t.snap("all strings without consecutive 1s", en=f"{len(ans)} strings.", hi=f"{len(ans)} strings.", final=True, arrays=[lst(ans, "ans")], cur=None)
DRY["optimal"] = {"input": "n = 3", "steps": t.steps()}
