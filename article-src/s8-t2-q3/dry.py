from dryhelp import step, arr, rec
A = [1, 2, 3]
o = []; out = []
for m in range(8):
    sub = [A[i] for i in range(3) if m >> i & 1]; out.append(str(sub).replace(" ", ""))
    o.append(step(arrays=[arr(list(format(m, "03b")), f"mask {m} (bit2 bit1 bit0)", ok=[2 - i for i in range(3) if m >> i & 1]), arr(out[-4:], "latest", ok=[len(out[-4:]) - 1])], check=f"bits {[i for i in range(3) if m >> i & 1]} → {sub}", en="Set bits choose elements.", hi="Set bits elements chunti.", title=f"mask {m}"))
o.append(step(arrays=[arr(out, "ans")], final=True, en="8 subsets.", hi="8 subsets."))
r = []; out2 = []
def go(i, cur, st):
    if i == 3:
        out2.append(str(cur).replace(" ", "")); r.append(rec(st, out=out2[-4:], outname="latest", outok=[len(out2[-4:]) - 1], en="Leaf.", hi="Leaf.", title=str(cur).replace(" ", ""))); return
    go(i + 1, cur + [A[i]], st + [f"pick {A[i]}"]); go(i + 1, cur, st + [f"skip {A[i]}"])
go(0, [], [])
r.append(rec([], out=out2, outname="ans", final=True, en="Same 8 subsets.", hi="Wahi 8 subsets."))
DRY = {"recursion": {"input": "nums = [1, 2, 3]", "steps": r}, "bitmask": {"input": "nums = [1, 2, 3]", "steps": o}}
