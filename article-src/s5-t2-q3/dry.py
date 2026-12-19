from dryhelp import step, arr
V = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
S = list("MCMXCIV"); n = 7
o = []; sm = 0
for i in range(n):
    cur = V[S[i]]; sub = i + 1 < n and cur < V[S[i + 1]]
    sm += -cur if sub else cur
    o.append(step(S, name="s", ptr={"i": i}, hl=[i, i + 1] if sub else None, ok=None if sub else [i], vars={"sum": sm}, changed=["sum"], check=(f"{S[i]}={cur} < next {S[i+1]}={V[S[i+1]]} → −{cur}" if sub else f"{S[i]}={cur} → +{cur}"), en=("Smaller before bigger: subtract." if sub else "Add."), hi=("Chhota bade se pehle: ghatao." if sub else "Jodo."), title=f"i = {i}"))
o.append(step(S, name="s", vars={"answer": sm}, final=True, en="1994.", hi="1994."))
R = "MCMXCIV".replace("CM", "DCCCC").replace("XC", "LXXXX").replace("IV", "IIII")
b = [step(arrays=[arr(S, "s")], check="CM → DCCCC, XC → LXXXX, IV → IIII", en="Rewrite subtractive pairs.", hi="Subtractive pairs rewrite.", title="rewrite"),
     step(arrays=[arr(list(R), "rewritten")], vars={"sum": " + ".join(str(V[c]) for c in R)[:40] + " …"}, check="add every symbol", en="Now only addition.", hi="Ab sirf jod.", title="add"),
     step(arrays=[arr(list(R), "rewritten")], vars={"answer": sum(V[c] for c in R)}, final=True, en="1994.", hi="1994.")]
T = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
num = 1994; ans = ""; r = []
for v, sy in T:
    while num >= v:
        num -= v; ans += sy
        r.append(step(arrays=[arr([x[1] for x in T], "symbols", ok=[[x[1] for x in T].index(sy)]), arr(list(ans), "ans")], vars={"num": num}, changed=["num"], check=f"take {sy} ({v})", en="Biggest value that fits.", hi="Sabse bada fit value.", title=f"num → {num}"))
r.append(step(arrays=[arr(list(ans), "ans")], vars={"answer": ans}, final=True, en="MCMXCIV.", hi="MCMXCIV."))
DRY = {"brute": {"input": 's = "MCMXCIV"', "steps": b}, "optimal": {"input": 's = "MCMXCIV"', "steps": o}, "reverse": {"input": "num = 1994", "steps": r}}
