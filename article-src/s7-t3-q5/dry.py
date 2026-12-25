from dryhelp import rec, arr
S = "aaab"
b = [rec(["cb(0)", "a→cb(1)", "a→cb(2)", "a→cb(3)"], extra=[arr(list(S), "s", ok=[0, 1, 2], hl=[3])], check='"b" not a word → false', en="Path a|a|a fails.", hi="a|a|a fail.", title="a|a|a"),
     rec(["cb(0)", "a→cb(1)", "a→cb(2)"], extra=[arr(list(S), "s", ok=[0, 1])], check='"ab" no → cb(2) = false', en="start 2 fails.", hi="start 2 fail.", title="cb(2)=F"),
     rec(["cb(0)", "a→cb(1)", "aa→cb(3)"], extra=[arr(list(S), "s", ok=[0, 1, 2])], check="cb(3) solved AGAIN → false", en="Repeated work.", hi="Kaam repeat.", title="repeat"),
     rec(["cb(0)", "aa→cb(2)"], extra=[arr(list(S), "s", ok=[0, 1])], check="cb(2) solved AGAIN → false", en="Repeated again.", hi="Phir repeat.", title="repeat"),
     rec([], vars={"answer": "false"}, final=True, en="Same suffixes solved many times.", hi="Same suffixes kai baar solve.")]
o = [rec(["cb(0)", "cb(1)", "cb(2)", "cb(3)"], extra=[arr(["?", "?", "?", "F"], "memo", ok=[3])], check="cb(3): 'b' no → memo[3] = F", en="Store false.", hi="False store.", title="memo 3"),
     rec(["cb(0)", "cb(1)", "cb(2)"], extra=[arr(["?", "?", "F", "F"], "memo", ok=[2])], check="cb(2): a→cb(3)=F (memo), ab no → memo[2] = F", en="Store false.", hi="False store.", title="memo 2"),
     rec(["cb(0)", "cb(1)"], extra=[arr(["?", "F", "F", "F"], "memo", ok=[1])], check="cb(1): a→memo[2]=F, aa→memo[3]=F → F", en="Answers read from memo.", hi="Answers memo se.", title="memo 1"),
     rec(["cb(0)"], extra=[arr(["F", "F", "F", "F"], "memo", ok=[0])], check="cb(0): a→memo[1]=F, aa→memo[2]=F → F", en="Each start solved once.", hi="Har start ek baar.", title="memo 0"),
     rec([], vars={"answer": "false"}, final=True, en="false, with no repeated work.", hi="false, bina repeat kaam.")]
DRY = {"brute": {"input": 's = "aaab", dict = [a, aa]', "steps": b}, "optimal": {"input": 's = "aaab", dict = [a, aa]', "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

s = "aaab"; D = {"a", "aa"}
for MODE in ("brute", "optimal"):
    memo = [None] * len(s)
    t = RT("canBreak(start): node = start index; label = result" + (" (memo hit = ⚡)" if MODE == "optimal" else ""), spread=0.8)
    def cb(st, edge):
        t.call(f"{st}", edge=edge)
        if st == len(s):
            t.snap(f"start = {st} == n → true", en="Reached the end.", hi="End tak pahunche.", title="true", vars={"start": st}, arrays=[lst(list(s), "s")])
            t.ret("T"); return True
        if MODE == "optimal" and memo[st] is not None:
            t.snap(f"start = {st}: memo[{st}] = {memo[st]} → reuse", en="Already solved.", hi="Pehle solve ho chuka.", title="memo hit", vars={"start": st}, arrays=[lst(["·" if m is None else ("T" if m else "F") for m in memo], "memo")])
            t.ret("⚡" + ("T" if memo[st] else "F")); return memo[st]
        for e in range(st + 1, len(s) + 1):
            w = s[st:e]
            if w in D:
                t.snap(f"start = {st}: '{w}' in dict → call canBreak({e})", en="Prefix is a word.", hi="Prefix ek word.", title=f"word {w}", vars={"start": st, "end": e}, arrays=[lst(list(s), "s", ptr={"start": st}, hl=list(range(st, e)))] + ([lst(["·" if m is None else ("T" if m else "F") for m in memo], "memo")] if MODE == "optimal" else []))
                if cb(e, w):
                    if MODE == "optimal": memo[st] = True
                    t.ret("T"); return True
        if MODE == "optimal": memo[st] = False
        t.snap(f"start = {st}: no prefix works → false" + (f", memo[{st}] = F" if MODE == "optimal" else ""), en="Dead end.", hi="Dead end.", title="false", vars={"start": st}, arrays=[lst(list(s), "s", ptr={"start": st})] + ([lst(["·" if m is None else ("T" if m else "F") for m in memo], "memo")] if MODE == "optimal" else []))
        t.ret("F"); return False
    r = cb(0, None)
    t.snap("'b' can never be matched", en="false.", hi="false.", final=True, vars={"answer": str(r).lower()}, cur=None)
    DRY[MODE] = {"input": 's = "aaab", dict = [a, aa]', "steps": t.steps()}
