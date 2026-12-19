from dryhelp import step
S = list("35427"); o = []
o.append(step(S, name="num", ptr={"i": 4}, ok=[0, 1, 2, 3, 4], check="num[4] = 7 is odd ✅ → prefix num[0..4]", en="First odd digit from the right.", hi="Right se pehla odd digit.", title="i = 4"))
o.append(step(S, name="num", ok=list(range(5)), vars={"answer": "35427"}, final=True, en="Whole string.", hi="Poori string."))
S2 = list("52")
o2 = [step(S2, name="num", ptr={"i": 1}, hl=[1], check="2 is even → move left", en="Even: keep scanning.", hi="Even: aage scan.", title="[2nd example] i = 1"),
      step(S2, name="num", ptr={"i": 0}, ok=[0], dim=[1], check="5 is odd ✅ → prefix \"5\"", en="Stop here.", hi="Yahin ruko.", title="[2nd example] i = 0")]
o = o[:1] + [step(S, name="num", ok=list(range(5)), vars={"answer": "35427"}, en="Example 1 answered. Another one:", hi="Example 1 ho gaya. Ek aur:", title="answer")] + o2 + [step(S2, name="num", ok=[0], vars={"answer": "5"}, final=True, en="\"5\".", hi="\"5\".")]
b = []; best = ""
for i in range(2):
    for j in range(i, 2):
        cur = "".join(S2[i:j + 1]); odd = int(S2[j]) % 2 == 1
        if odd and (not best or len(cur) > len(best) or (len(cur) == len(best) and cur > best)): best = cur
        b.append(step(S2, name="num", ok=list(range(i, j + 1)) if odd else None, hl=None if odd else list(range(i, j + 1)), vars={"best": best or '""'}, check=f"\"{cur}\" " + ("odd" if odd else "even"), en="Try every substring.", hi="Har substring try.", title=f"i={i}, j={j}"))
b.append(step(S2, name="num", ok=[0], vars={"answer": best}, final=True, en="\"5\".", hi="\"5\"."))
DRY = {"brute": {"input": 'num = "52"', "steps": b}, "optimal": {"input": 'num = "35427" (then "52")', "steps": o}}
