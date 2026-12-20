from dryhelp import step, arr, rec
A = [1, 2, 3]
b = []; out = []
for m in range(8):
    sub = [A[i] for i in range(3) if m >> i & 1]; out.append(str(sub).replace(" ", ""))
    b.append(step(arrays=[arr(list(format(m, "03b")), "mask bits (2 1 0)"), arr(out[-4:], "latest subsets", ok=[len(out[-4:]) - 1])], check=f"mask {m} → {sub}", en="Bits pick the elements.", hi="Bits elements choose karte.", title=f"mask {m}"))
b.append(step(arrays=[arr(out, "ans")], final=True, en="8 subsets.", hi="8 subsets."))
o = []; out2 = []
def go(i, cur, st):
    if i == 3:
        out2.append(str(cur).replace(" ", "")); o.append(rec(st, out=out2[-4:], outname="latest", outok=[len(out2[-4:]) - 1], check=f"i = 3 → save {cur}", en="Leaf: one subset.", hi="Leaf: ek subset.", title=str(cur).replace(" ", ""))); return
    go(i + 1, cur + [A[i]], st + [f"pick {A[i]}"])
    go(i + 1, cur, st + [f"skip {A[i]}"])
go(0, [], [])
o.append(rec([], out=out2, outname="ans", final=True, en="Same 8 subsets, pick-first order.", hi="Wahi 8 subsets, pick-first order."))
DRY = {"bitmask": {"input": "nums = [1, 2, 3]", "steps": b}, "recursion": {"input": "nums = [1, 2, 3]", "steps": o}}
