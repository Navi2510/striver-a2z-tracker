from dryhelp import rec
M = {"2": "abc", "3": "def"}
o = []; out = []
def go(i, cur, st):
    if i == 2:
        out.append(cur); o.append(rec(st, out=list(out), outname="ans", outok=[len(out) - 1], check=f'"{cur}" complete', en="Record.", hi="Record.", title=cur)); return
    for ch in M["23"[i]]:
        go(i + 1, cur + ch, st + [f"{'23'[i]}→{ch}"])
go(0, "", [])
o.append(rec([], out=out, outname="ans", final=True, en="3 × 3 = 9 strings.", hi="3 × 3 = 9 strings."))
DRY = {"optimal": {"input": 'digits = "23"', "steps": o}}
