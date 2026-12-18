from dryhelp import step
def run(a, early):
    n = len(a); s = []
    for i in range(n - 1, 0, -1):
        sw = False
        for j in range(i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]; sw = True
                s.append(step(a, ptr={"j": j, "j+1": j + 1}, hl=[j, j + 1], ok=list(range(i + 1, n)), check=f"{a[j+1]} > {a[j]} → swap", en=f"Swap {a[j+1]} and {a[j]}.", hi=f"{a[j+1]} aur {a[j]} swap.", title=f"pass i={i}, j={j}"))
            else:
                s.append(step(a, ptr={"j": j, "j+1": j + 1}, ok=list(range(i + 1, n)), check=f"{a[j]} > {a[j+1]} ❌", en="In order.", hi="Order me hai.", title=f"pass i={i}, j={j}"))
        s[-1]["note"] = {"en": s[-1]["note"]["en"] + f" Pass done: {a[i]} is final.", "hi": s[-1]["note"]["hi"] + f" Pass khatam: {a[i]} final."}
        if early and not sw:
            s.append(step(a, ok=list(range(n)), check="swapped == false → break", en="No swap in this pass → sorted.", hi="Is pass me swap nahi → sorted.", title="early exit")); break
    s.append(step(a, ok=list(range(n)), final=True, en=f"Sorted {a}.", hi=f"Sorted {a}."))
    return s
DRY = {"brute": {"input": "arr = [5, 1, 4, 2]", "steps": run([5, 1, 4, 2], False)}, "optimal": {"input": "arr = [1, 2, 4, 3]", "steps": run([1, 2, 4, 3], True)}}
