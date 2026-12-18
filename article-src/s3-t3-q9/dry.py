from dryhelp import step
A = [3, 1, 2, 5, 3]
b = [step(A, hl=[0, 4], vars={"count(3)": 2}, check="3 appears twice → repeating", en="Repeating found.", hi="Repeating mila.", title="x = 3"),
     step(A, vars={"count(4)": 0}, check="4 appears 0 times → missing", en="Missing found.", hi="Missing mila.", title="x = 4"),
     step(A, vars={"answer": "[3, 4]"}, final=True, en="Return [3, 4].", hi="[3, 4] return.")]
h = [step(A, vars={"hash[1..5]": "[1, 1, 2, 0, 1]"}, check="count pass", en="hash[3] = 2, hash[4] = 0.", hi="hash[3] = 2, hash[4] = 0.", title="count"),
     step(A, vars={"answer": "[3, 4]"}, final=True, en="Read off 3 and 4.", hi="3 aur 4 padho.")]
m = [step(A, vars={"S": 14, "Sn": 15, "val1 = X−Y": -1}, check="14 − 15 = −1", en="Sum equation.", hi="Sum equation.", title="sums"),
     step(A, vars={"S2": 48, "S2n": 55, "X²−Y²": -7}, check="48 − 55 = −7", en="Squares equation.", hi="Squares equation.", title="squares"),
     step(A, vars={"val2 = X+Y": 7}, check="−7 / −1 = 7", en="Divide by X − Y.", hi="X − Y se divide.", title="X + Y"),
     step(A, vars={"X": 3, "Y": 4}, check="X = (−1 + 7)/2 = 3, Y = 3 − (−1) = 4", final=True, en="Solve.", hi="Solve.")]
x = [step(A, vars={"xr": "3 ^ 4 = 7 (0111)"}, check="XOR of a and 1..5", en="Everything else cancels.", hi="Baaki sab cancel.", title="xr"),
     step(A, vars={"bit": "7 & -7 = 1"}, check="lowest set bit = 1", en="X and Y differ in bit 0.", hi="X aur Y bit 0 me alag.", title="bit"),
     step(A, vars={"one (odd)": 3, "zero (even)": 4}, check="group by bit", en="Odd values XOR to 3, even to 4.", hi="Odd ka XOR 3, even ka 4.", title="groups"),
     step(A, vars={"answer": "[3, 4]"}, check="3 appears twice → [3, 4]", final=True, en="3 is the repeating one.", hi="3 repeating hai.")]
I = "a = [3, 1, 2, 5, 3]"
DRY = {"brute": {"input": I, "steps": b}, "better": {"input": I, "steps": h}, "optimalMath": {"input": I, "steps": m}, "optimalXor": {"input": I, "steps": x}}
