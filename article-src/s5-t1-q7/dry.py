from dryhelp import step, arr
S, T = "rat", "car"
o = []; f = {}
for i in range(3):
    f[S[i]] = f.get(S[i], 0) + 1; f[T[i]] = f.get(T[i], 0) - 1
    o.append(step(arrays=[arr(list(S), "s", ptr={"i": i}, hl=[i]), arr(list(T), "t", ptr={"i": i}, hl=[i])], vars={k: v for k, v in sorted(f.items())}, check=f"freq[{S[i]}]++, freq[{T[i]}]--", en="s adds, t removes.", hi="s jodta, t ghatata.", title=f"i = {i}"))
o.append(step(arrays=[arr(list(S), "s"), arr(list(T), "t")], vars={"c": -1, "t": 1, "answer": "false"}, final=True, en="Non-zero counts left.", hi="Non-zero counts bache."))
b = [step(arrays=[arr(sorted(S), "sorted s", hl=[0, 1]), arr(sorted(T), "sorted t", hl=[0, 1])], check="\"art\" vs \"acr\": differ at index 1", en="Sort both and compare.", hi="Dono sort karke compare.", title="sort"),
     step(arrays=[arr(sorted(S), "sorted s"), arr(sorted(T), "sorted t")], vars={"answer": "false"}, final=True, en="Not anagrams.", hi="Anagram nahi.")]
I = 's = "rat", t = "car"'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
