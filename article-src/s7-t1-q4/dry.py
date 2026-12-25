from dryhelp import step, arr, rec
b = [step(arrays=[arr([3, 1, 2], "stack (bottom→top)"), arr([2, 1, 3], "vals")], check="pop all", en="Empty into a list.", hi="List me nikalo.", title="pop"),
     step(arrays=[arr([1, 2, 3], "vals", ok=[0, 1, 2])], check="sort ascending", en="Sort.", hi="Sort.", title="sort"),
     step(arrays=[arr([1, 2, 3], "stack (bottom→top)", ok=[2])], final=True, check="push 1, 2, 3", en="3 on top.", hi="3 top pe.")]
o = [rec(["sort([3,1,2])"], extra=[arr([3, 1], "stack")], check="pop 2, sort the rest", en="Hold 2.", hi="2 hold.", title="pop 2"),
     rec(["sort([3,1,2])", "sort([3,1])"], extra=[arr([3], "stack")], check="pop 1, sort the rest", en="Hold 1.", hi="1 hold.", title="pop 1"),
     rec(["sort([3,1,2])", "sort([3,1])", "sort([3])"], extra=[arr(["∅"], "stack")], check="pop 3; empty → insert 3", en="Base case, then insert 3.", hi="Base case, phir 3 insert.", title="pop 3"),
     rec(["sort([3,1,2])", "sort([3,1])", "ins(1)"], extra=[arr(["∅"], "stack")], check="top 3 > 1 → hold 3, insert 1 into empty", en="3 is bigger than 1.", hi="3, 1 se bada.", title="insert 1"),
     rec(["sort([3,1,2])"], extra=[arr([1, 3], "stack", ok=[0, 1])], check="push 1, then push 3 back", en="[1, 3] sorted.", hi="[1, 3] sorted.", title="after 1"),
     rec(["sort([3,1,2])", "ins(2)"], extra=[arr([1], "stack")], check="top 3 > 2 → hold 3; top 1 ≤ 2 → push 2", en="Dig until top ≤ 2.", hi="top ≤ 2 tak khodo.", title="insert 2"),
     rec([], extra=[arr([1, 2, 3], "stack", ok=[0, 1, 2])], final=True, check="push 3 back", en="Sorted, 3 on top.", hi="Sorted, 3 top pe.")]
DRY = {"brute": {"input": "bottom → top: [3, 1, 2]", "steps": b}, "optimal": {"input": "bottom → top: [3, 1, 2]", "steps": o}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

st = [3, 1, 2]
t = RT("S = sortStack, I x = insertSorted(x); label = stack after the call (bottom → top)")
def ins(x):
    t.call(f"I{x}")
    if not st or st[-1] <= x:
        why = "empty" if not st else f"top {st[-1]} ≤ {x}"
        st.append(x)
        t.snap(f"insertSorted({x}): {why} → push {x}", en="Insert here.", hi="Yahin insert.", title=f"push {x}", arrays=[lst(st, "stack (bottom → top)", hl=[len(st) - 1])], vars={"x": x})
        t.ret(S(st)); return
    top = st.pop()
    t.snap(f"insertSorted({x}): top {top} > {x} → pop {top}, insert {x} lower", en="Hold the bigger top aside.", hi="Bada top side me rakho.", title=f"hold {top}", arrays=[lst(st, "stack (bottom → top)"), lst([top], "held")], vars={"x": x, "top": top})
    ins(x)
    st.append(top)
    t.snap(f"back in insertSorted({x}): push held {top} back on top", en="Put the held top back.", hi="Held top wapas.", title=f"push {top}", arrays=[lst(st, "stack (bottom → top)", hl=[len(st) - 1])], vars={"x": x, "top": top})
    t.ret(S(st))
def srt():
    t.call("S")
    if not st:
        t.snap("sortStack: empty → return", en="Base case.", hi="Base case.", title="empty", arrays=[lst(st, "stack (bottom → top)")])
        t.ret("[]"); return
    top = st.pop()
    t.snap(f"sortStack: pop {top}, sort the rest {S(st)} first", en="Take the top out, recurse.", hi="Top nikaalo, recursion.", title=f"pop {top}", arrays=[lst(st, "stack (bottom → top)"), lst([top], "held")], vars={"top": top})
    srt()
    t.snap(f"back in sortStack: rest sorted {S(st)} → insertSorted({top})", en="Insert the held value in order.", hi="Held value order me daalo.", title=f"insert {top}", arrays=[lst(st, "stack (bottom → top)"), lst([top], "held")], vars={"top": top})
    ins(top)
    t.ret(S(st))
srt()
t.snap("stack sorted, largest on top", en="[1, 2, 3] bottom → top.", hi="[1, 2, 3] bottom → top.", final=True, arrays=[lst(st, "stack (bottom → top)")], cur=None)
DRY["optimal"] = {"input": "bottom → top: [3, 1, 2]", "steps": t.steps()}
