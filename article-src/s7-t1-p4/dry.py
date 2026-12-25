from dryhelp import step, arr, graph, gstep, mstep
from treesim import gcard, grid, lst
from collections import deque

from dryhelp import step
import itertools
allp = ["".join(map(str, p)) for p in itertools.permutations([1, 2, 3])]
b = [step(arrays=[lst(allp, "all permutations (generated)")], check="generate all 3! = 6 with recursion", en="Recursion order.", hi="Recursion order.", title="generate")]
allp.sort()
b.append(step(arrays=[lst(allp, "sorted", hl=[2])], vars={"k": 3, "index": 2}, check="sort → k = 3 → index k − 1 = 2", en="Pick index k − 1.", hi="Index k − 1 lo.", title="sort + pick"))
b.append(step(arrays=[lst(allp, "sorted", ok=[2])], vars={"answer": '"' + allp[2] + '"'}, final=True, en="213.", hi="213."))
nums = [1, 2, 3, 4]; k = 16; fact = 6; ans = ""; s = []; rnd = 0
def blocks(nums, fact, pick):
    lv = ["·"] + [str(x) for x in nums]
    pos = {"·": ((len(nums) - 1) / 2, 0)}
    for i, x in enumerate(nums): pos[str(x)] = (i, 1)
    lab = {str(x): f"{i * fact} – {(i + 1) * fact - 1}" for i, x in enumerate(nums)}
    return dict(nodes=lv, edges=[["·", str(x)] for x in nums], pos=pos), lab
s.append(step(arrays=[lst(nums, "numbers"), lst(["∅"], "ans")], vars={"n": 4, "k": 17, "k (0-based)": 16, "fact": 6}, check="k = 17 − 1 = 16; fact = (4 − 1)! = 6", en="Case 1: make k 0-based.", hi="Case 1: k ko 0-based.", title="setup"))
while True:
    rnd += 1
    G, lab = blocks(nums, fact, k // fact)
    idx = k // fact; d = nums[idx]
    s.append(gcard(G, hl=str(d), lab=lab, arrays=[lst(nums, "numbers", hl=[idx]), lst(list(ans) or ["∅"], "ans")], vars={"k": k, "fact": fact, "k / fact": idx}, check=f"round {rnd}: block size {fact}; {k} / {fact} = {idx} → digit {d} (ranks {idx * fact}–{(idx + 1) * fact - 1})", en="Case 2: which block holds rank k?", hi="Case 2: rank k kaunse block me?", title=f"round {rnd}: pick {d}"))
    ans += str(d); nums.pop(idx)
    if not nums: break
    nk = k % fact; nf = fact // len(nums)
    s.append(step(arrays=[lst(nums, "numbers"), lst(list(ans), "ans", ok=list(range(len(ans))))], vars={"k": nk, "fact": nf}, changed=["k", "fact"], check=f"k = {k} % {fact} = {nk}; fact = {fact} / {len(nums)} = {nf}", en="Case 3: go inside the block.", hi="Case 3: block ke andar.", title=f"round {rnd}: shrink"))
    k, fact = nk, nf
s.append(step(arrays=[lst(list(ans), "ans", ok=list(range(len(ans))))], vars={"answer": '"' + ans + '"'}, final=True, en="17th permutation of 1..4.", hi="1..4 ka 17th permutation."))
DRY = {"brute": {"input": "n = 3, k = 3", "steps": b}, "optimal": {"input": "n = 4, k = 17", "steps": s}}

# ===== recursion-tree dry runs (rectree) =====
from rectree import RT, board
from treesim import lst
try:
    DRY
except NameError:
    DRY = {}
def S(x): return "[" + ",".join(map(str, x)) + "]"

allp = []
t = RT("brute: swap recursion on '123'; node = string after swaps", spread=0.8)
def go(ind, s, edge):
    t.call("".join(s), edge=edge)
    if ind == 3:
        allp.append("".join(s))
        t.snap(f"ind = 3 → add {''.join(s)}", en="Leaf.", hi="Leaf.", title="".join(s), arrays=[lst(allp, "all")], vars={"ind": ind})
        t.ret(); return
    for i in range(ind, 3):
        s[ind], s[i] = s[i], s[ind]
        go(ind + 1, s, f"{ind}↔{i}")
        s[ind], s[i] = s[i], s[ind]
    t.ret()
go(0, list("123"), None)
srt = sorted(allp)
t.snap(f"sort → {srt}; k = 3 → index 2 = {srt[2]}", en="Pick index k − 1.", hi="Index k − 1.", final=True, arrays=[lst(srt, "sorted", ok=[2])], vars={"answer": srt[2]}, cur=None)
DRY["brute"] = {"input": "n = 3, k = 3", "steps": t.steps()}
