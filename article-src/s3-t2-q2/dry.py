from dryhelp import step
A = [2, 0, 2, 1, 1, 0]
b = [step(A, en="Original.", hi="Original.", title="start"), step(sorted(A), ok=list(range(6)), final=True, check="sort()", en="Sorted.", hi="Sorted.")]
c = [step(A, vars={"c0": 2, "c1": 2, "c2": 2}, check="count pass", en="Two of each.", hi="Har ek ke do.", title="count"),
     step([0, 0, 1, 1, 2, 2], ok=list(range(6)), final=True, check="write 0,0 | 1,1 | 2,2", en="Overwrite in order.", hi="Order me overwrite.")]
a = A[:]; lo = mi = 0; hi = 5; o = []
while mi <= hi:
    v = a[mi]
    if v == 0:
        a[lo], a[mi] = a[mi], a[lo]; chk = f"nums[mid]=0 → swap(low={lo}, mid={mi}), low++, mid++"; lo += 1; mi += 1; en, h_ = "0 goes to the 0-zone.", "0, 0-zone me."
    elif v == 1:
        chk = "nums[mid]=1 → mid++"; mi += 1; en, h_ = "1 is already in the middle zone.", "1 pehle se middle zone me."
    else:
        a[mi], a[hi] = a[hi], a[mi]; chk = f"nums[mid]=2 → swap(mid={mi}, high={hi}), high--"; hi -= 1; en, h_ = "2 goes to the 2-zone; mid stays (new value unchecked).", "2, 2-zone me; mid wahin (naya value unchecked)."
    p = {"low": lo, "mid": mi, "high": hi}
    inv = {}
    for k_, v_ in p.items():
        if 0 <= v_ < 6: inv.setdefault(v_, []).append(k_)
    o.append(step(a, ptr={",".join(v_): k_ for k_, v_ in inv.items()}, ok=list(range(lo)) + list(range(hi + 1, 6)), check=chk, en=en, hi=h_, title=f"mid = {mi}"))
o.append(step(a, ok=list(range(6)), final=True, check="mid > high → stop", en=f"Sorted {a}.", hi=f"Sorted {a}."))
I = "nums = [2, 0, 2, 1, 1, 0]"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": c}, "optimal": {"input": I, "steps": o}}
