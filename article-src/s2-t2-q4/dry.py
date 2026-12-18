from dryhelp import step
a = [4, 6, 2, 5, 7, 9, 1, 3]; n = len(a); s = []; done = set()
def part(lo, hi):
    pv = a[lo]; i, j = lo, hi
    s.append(step(a, ptr={"low": lo, "high": hi} if lo != hi else {"low,high": lo}, hl=[lo], ok=sorted(done), dim=[k for k in range(n) if k < lo or k > hi], vars={"pivot": pv}, en=f"Partition arr[{lo}..{hi}] around {pv}.", hi=f"arr[{lo}..{hi}] ko {pv} ke around partition.", title=f"qs({lo}, {hi})"))
    while i < j:
        while i <= hi - 1 and a[i] <= pv: i += 1
        while j >= lo + 1 and a[j] > pv: j -= 1
        if i < j:
            a[i], a[j] = a[j], a[i]
            s.append(step(a, ptr={"i": i, "j": j}, hl=[i, j], ok=sorted(done), dim=[k for k in range(n) if k < lo or k > hi], vars={"pivot": pv}, check=f"arr[i] > {pv}, arr[j] <= {pv} → swap", en=f"Swap {a[j]} and {a[i]}.", hi=f"{a[j]} aur {a[i]} swap.", title="swap i, j"))
    a[lo], a[j] = a[j], a[lo]; done.add(j)
    s.append(step(a, ptr={"j": j}, hl=[j], ok=sorted(done - {j}), dim=[k for k in range(n) if k < lo or k > hi], vars={"pivot": pv}, check=f"i, j crossed → swap pivot with arr[{j}]", en=f"Pivot {pv} is final at index {j}.", hi=f"Pivot {pv} index {j} pe final.", title="place pivot"))
    return j
def qs(lo, hi):
    if lo < hi:
        p = part(lo, hi); qs(lo, p - 1); qs(p + 1, hi)
    elif lo == hi: done.add(lo)
qs(0, n - 1)
s.append(step(a, ok=list(range(n)), final=True, en=f"Sorted {a}.", hi=f"Sorted {a}."))
DRY = {"optimal": {"input": "arr = [4, 6, 2, 5, 7, 9, 1, 3]", "steps": s}}
