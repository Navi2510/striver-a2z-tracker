from dryhelp import step, ll, arr
A = [1, 2, 7, 8]; Bv = [3, 7, 8]
b = [step(arrays=[ll(A, name="A", ok=[0, 1, 2, 3]), arr(A, "seen")], check="store all nodes of A", en="Set of A.", hi="A ka set.", title="store A"),
     step(arrays=[ll(Bv, name="B", ptr={"temp": 0}, hl=[0])], check="3 not in seen", en="Walk B.", hi="B pe chalo.", title="B node 3"),
     step(arrays=[ll(Bv, name="B", ptr={"temp": 1}, ok=[1])], check="7 is in seen (same node)", vars={"answer": 7}, en="Found.", hi="Mila.", title="B node 7"),
     step(arrays=[ll(A, name="A", ok=[2, 3]), ll(Bv, name="B", ok=[1, 2])], vars={"answer": 7}, final=True, en="Intersection = 7.", hi="Intersection = 7.")]
bt = [step(arrays=[ll(A, name="A"), ll(Bv, name="B")], vars={"n1": 4, "n2": 3}, check="A is longer by 1", en="Count lengths.", hi="Lengths count.", title="lengths"),
      step(arrays=[ll(A, name="A", ptr={"a": 1}, dim=[0]), ll(Bv, name="B", ptr={"b": 0})], check="skip 1 node of A", en="Now equally far from the end.", hi="Ab end se barabar door.", title="skip"),
      step(arrays=[ll(A, name="A", ptr={"a": 2}, ok=[2]), ll(Bv, name="B", ptr={"b": 1}, ok=[1])], check="2 ≠ 3 → move; now both at 7 → equal", en="Walk together.", hi="Saath chalo.", title="walk"),
      step(arrays=[ll(A, name="A", ok=[2])], vars={"answer": 7}, final=True, en="Intersection = 7.", hi="Intersection = 7.")]
pa = ["1", "2", "7", "8", "null", "3", "7"]; pb = ["3", "7", "8", "null", "1", "2", "7"]
o = []
for i in range(len(pa)):
    eq = pa[i] == pb[i] and i == len(pa) - 1
    o.append(step(arrays=[arr(pa[:i + 1], "a's path", hl=[i], ok=[i] if eq else None), arr(pb[:i + 1], "b's path", hl=[i], ok=[i] if eq else None)], check=f"a = {pa[i]}, b = {pb[i]}" + (" → same node ✅" if eq else ""), en="null → jump to the other head." if "null" in (pa[i], pb[i]) else "Move both.", hi="null → doosre head pe jump." if "null" in (pa[i], pb[i]) else "Dono aage.", title=f"step {i}"))
o.append(step(arrays=[ll(A, name="A", ok=[2]), ll(Bv, name="B", ok=[1])], vars={"answer": 7}, final=True, en="Both travelled 6 moves and met at 7.", hi="Dono 6 moves chale aur 7 pe mile."))
DRY = {"brute": {"input": "A = 1 → 2 → 7 → 8, B = 3 → 7 → 8 (7 shared)", "steps": b}, "better": {"input": "A = 1 → 2 → 7 → 8, B = 3 → 7 → 8 (7 shared)", "steps": bt},
       "optimal": {"input": "A = 1 → 2 → 7 → 8, B = 3 → 7 → 8 (7 shared)", "steps": o}}
