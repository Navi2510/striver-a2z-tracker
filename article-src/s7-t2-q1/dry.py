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
