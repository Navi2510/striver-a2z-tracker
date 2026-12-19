from dryhelp import step, arr
S = [1, 13, 17, 23]; k = 5; G = [S[i+1] - S[i] for i in range(3)]
hm = [0, 0, 0]; b = []
for s in range(1, k + 1):
    secs = [round(G[i] / (hm[i] + 1), 2) for i in range(3)]; mi = max(range(3), key=lambda i: G[i] / (hm[i] + 1))
    b.append(step(arrays=[arr(G, "gap length"), arr(secs, "section now", hl=[mi]), arr(hm, "howMany", hl=[mi])], check=f"longest section {secs[mi]} in gap {mi} → add a station", en="Split the longest section.", hi="Sabse lamba section todo.", title=f"station {s}"))
    hm[mi] += 1
secs = [round(G[i] / (hm[i] + 1), 2) for i in range(3)]
b.append(step(arrays=[arr(G, "gap length"), arr(secs, "section now", ok=[secs.index(max(secs))]), arr(hm, "howMany")], vars={"answer": max(secs)}, final=True, en="Max section = 3.", hi="Max section = 3."))
import heapq, math
h = [(-g, i) for i, g in enumerate(G)]; heapq.heapify(h); hm = [0, 0, 0]; hb = []
for s in range(1, k + 1):
    L, i = heapq.heappop(h); hm[i] += 1; nl = G[i] / (hm[i] + 1); heapq.heappush(h, (-nl, i))
    hb.append(step(arrays=[arr([round(-x[0], 2) for x in sorted(h)], "heap (max first)", hl=[0])], vars={"popped": f"{round(-L, 2)} (gap {i})", "pushed": round(nl, 2)}, changed=["popped", "pushed"], en="Pop the longest, push its new section.", hi="Sabse lamba pop, naya section push.", title=f"station {s}"))
hb.append(step(arrays=[arr([round(-x[0], 2) for x in sorted(h)], "heap", ok=[0])], vars={"answer": round(-h[0][0], 2)}, final=True, en="Top = 3.", hi="Top = 3."))
def need(d): return sum(math.ceil(g / d) - 1 for g in G)
lo, hi = 0.0, 12.0; o = []
for it in range(7):
    m = (lo + hi) / 2; nd = need(m); big = nd > k
    o.append(step(arrays=[arr(G, "gap length"), arr([math.ceil(g / m) - 1 for g in G], "stations needed")], vars={"low": round(lo, 4), "mid": round(m, 4), "high": round(hi, 4)}, check=f"needed({round(m, 4)}) = {nd} " + ("> 5 → low = mid" if big else "<= 5 → high = mid"), en="Halve the real range.", hi="Real range aadhi karo.", title=f"iteration {it + 1}"))
    if big: lo = m
    else: hi = m
o.append(step(arrays=[arr(G, "gap length")], vars={"low": round(lo, 4), "high": round(hi, 4), "converges to": 3.0}, final=True, en="…keeps halving until high − low ≤ 1e-6 → 3.0.", hi="…high − low ≤ 1e-6 tak aadha → 3.0."))
I = "stations = [1, 13, 17, 23], k = 5"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": hb}, "optimal": {"input": I, "steps": o}}
