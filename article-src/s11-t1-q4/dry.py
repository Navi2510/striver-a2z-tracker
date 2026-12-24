from dryhelp import step, arr
A = [3, 5, 9, 6, 8, 20, 10, 12, 18, 9]
b = [step(arrays=[arr(sorted(A), "sorted")], check="ascending", en="Sort.", hi="Sort.", title="sort"),
     step(arrays=[arr(sorted(A, reverse=True), "desc", ok=[0])], check="descending → parent always ≥ children", en="Descending is a max-heap.", hi="Descending = max-heap.", title="reverse"),
     step(vars={"answer": str(sorted(A, reverse=True))}, final=True, en="Valid max-heap.", hi="Valid max-heap.")]
def sim():
    a = list(A); n = len(a); out = []
    for i in range((n - 2) // 2, -1, -1):
        start = i; sw = []
        while True:
            l, r, big = 2 * i + 1, 2 * i + 2, i
            if l < n and a[l] > a[big]: big = l
            if r < n and a[r] > a[big]: big = r
            if big == i: break
            sw.append(f"{a[i]}↔{a[big]}"); a[i], a[big] = a[big], a[i]; i = big
        out.append(step(arrays=[arr(a, "arr", hl=[start])], check=("swap " + ", ".join(sw)) if sw else "already ≥ children", en=f"heapify({start}).", hi=f"heapify({start}).", title=f"i = {start}"))
    out.append(step(vars={"answer": str(a)}, final=True, en="Every parent ≥ children now.", hi="Ab har parent ≥ children."))
    return out
DRY = {"brute": {"input": "arr = [3, 5, 9, 6, 8, 20, 10, 12, 18, 9]", "steps": b}, "optimal": {"input": "arr = [3, 5, 9, 6, 8, 20, 10, 12, 18, 9]", "steps": sim()}}
