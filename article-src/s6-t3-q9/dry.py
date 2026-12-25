from dryhelp import step, ll
A = [1, 2, 3, 4, 5]
b = [step(arrays=[ll(A, ok=list(range(5)))], vars={"len": 5}, check="len = 5; target = 5 − 2 + 1 = 4th", en="Count and locate.", hi="Count karo aur locate karo.", title="count"),
     step(arrays=[ll(A, ptr={"temp": 0})], vars={"moves": "0 / 2"}, check="need len − n − 1 = 2 moves", en="Start at head.", hi="Head se start.", title="walk"),
     step(arrays=[ll(A, ptr={"temp": 2}, dim=[3])], vars={"moves": "2 / 2"}, changed=["moves"], check="temp = 3 (node before target 4)", en="Stop before the target.", hi="Target ke pehle ruko.", title="stop"),
     step(arrays=[ll([1, 2, 3, 5], ptr={"temp": 2})], check="temp.next = temp.next.next", en="Skip 4.", hi="4 skip karo.", title="skip"),
     step(arrays=[ll([1, 2, 3, 5])], final=True, en="1 → 2 → 3 → 5", hi="1 → 2 → 3 → 5")]
o = [step(arrays=[ll(A, ptr={"slow": 0, "fast": 2})], check="fast moved n = 2 times", en="Gap of 2.", hi="2 ka gap.", title="gap")]
s, f = 0, 2
while f < 4:
    s += 1; f += 1
    o.append(step(arrays=[ll(A, ptr={"slow": s, "fast": f})], check=f"slow {A[s]}, fast {A[f]}" + (" → fast is last, stop" if f == 4 else ""), en="Move both.", hi="Dono move.", title=f"move {s}"))
o.append(step(arrays=[ll([1, 2, 3, 5], ptr={"slow": 2})], check="slow.next = slow.next.next", en="Remove 4.", hi="4 hatao.", title="skip"))
o.append(step(arrays=[ll([1, 2, 3, 5])], final=True, en="1 → 2 → 3 → 5", hi="1 → 2 → 3 → 5"))
DRY = {"brute": {"input": "1 → 2 → 3 → 4 → 5, n = 2", "steps": b}, "optimal": {"input": "1 → 2 → 3 → 4 → 5, n = 2", "steps": o}}
