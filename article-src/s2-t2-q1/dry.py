from dryhelp import step, arr
a = [4, 1, 3, 9, 7]; s = []
def srt(lo, hi, depth):
    if lo >= hi:
        return
    mid = (lo + hi) // 2
    s.append(step(arrays=[arr(a, "arr", ptr={"low": lo, "mid": mid, "high": hi} if lo != mid else {"low,mid": lo, "high": hi}, hl=list(range(lo, hi + 1)))], check=f"split [{lo}..{hi}] → [{lo}..{mid}] + [{mid+1}..{hi}]", en=f"Divide {a[lo:hi+1]}.", hi=f"{a[lo:hi+1]} ko todo.", title=f"sort({lo}, {hi})"))
    srt(lo, mid, depth + 1); srt(mid + 1, hi, depth + 1)
    L_, R_ = a[lo:mid + 1], a[mid + 1:hi + 1]
    a[lo:hi + 1] = sorted(a[lo:hi + 1])
    s.append(step(arrays=[arr(a, "arr", ok=list(range(lo, hi + 1)))], check=f"merge {L_} + {R_} → {a[lo:hi+1]}", en=f"Merge the two sorted halves.", hi="Dono sorted halves merge.", title=f"merge({lo}, {mid}, {hi})"))
srt(0, 4, 0)
s.append(step(a, ok=list(range(5)), final=True, en=f"Sorted {a}.", hi=f"Sorted {a}."))
DRY = {"optimal": {"input": "arr = [4, 1, 3, 9, 7]", "steps": s}}
