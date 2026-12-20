from dryhelp import step, arr, rec
S = list("  -123x")
it = [step(arrays=[arr(S, "s", ptr={"i": 2}, dim=[0, 1])], vars={"sign": -1}, check="skip 2 spaces, read '-'", en="Spaces and sign.", hi="Spaces aur sign.", title="prefix")]
num = 0
for k, i in enumerate([3, 4, 5]):
    num = num * 10 + int(S[i])
    it.append(step(arrays=[arr(S, "s", ptr={"i": i}, ok=list(range(3, i + 1)))], vars={"num": num}, changed=["num"], check=f"num = {num // 10} * 10 + {S[i]} = {num}", en="Append the digit.", hi="Digit jodo.", title=f"digit {S[i]}"))
it.append(step(arrays=[arr(S, "s", ptr={"i": 6}, hl=[6])], vars={"answer": -123}, final=True, check="'x' is not a digit → stop", en="−1 × 123 = −123", hi="−1 × 123 = −123"))
r = [rec(["h(i=3,num=0)"], extra=[arr(S, "s", ptr={"i": 3})], check="'1' → num = 1", en="First digit.", hi="Pehla digit.", title="call 1"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)"], extra=[arr(S, "s", ptr={"i": 4})], check="'2' → num = 12", en="num is passed down.", hi="num neeche pass hota.", title="call 2"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)", "h(i=5,num=12)"], extra=[arr(S, "s", ptr={"i": 5})], check="'3' → num = 123", en="Next digit.", hi="Agla digit.", title="call 3"),
     rec(["h(i=3,num=0)", "h(i=4,num=1)", "h(i=5,num=12)", "h(i=6,num=123)"], extra=[arr(S, "s", ptr={"i": 6}, hl=[6])], check="'x' → base case → return -123", en="Base case.", hi="Base case.", title="base"),
     rec([], vars={"answer": -123}, final=True, en="−123 is returned up through every call.", hi="−123 har call se upar return hota.")]
DRY = {"brute": {"input": 's = "  -123x"', "steps": it}, "optimal": {"input": 's = "  -123x"', "steps": r}}
