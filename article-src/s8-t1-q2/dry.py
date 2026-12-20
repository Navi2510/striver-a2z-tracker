from dryhelp import step, arr
b = [step(arrays=[arr(list("1101"), "n = 13")], vars={"k": 2}, check="13 / 2 = 6 (110)", en="Drop the last digit.", hi="Last digit giraao.", title="÷2"),
     step(arrays=[arr(list("110"), "n = 6")], check="6 / 2 = 3 (11)", en="Again.", hi="Phir.", title="÷2"),
     step(arrays=[arr(list("11"), "n = 3", ok=[1])], vars={"answer": "true"}, final=True, check="3 % 2 = 1", en="Bit 2 was 1.", hi="Bit 2, 1 tha.")]
l = [step(arrays=[arr(list("1101"), "n"), arr(list("0100"), "1 << 2", ok=[1])], check="mask has only bit 2", en="Build the mask.", hi="Mask banao.", title="mask"),
     step(arrays=[arr(list("0100"), "n & mask", ok=[1])], vars={"answer": "true"}, final=True, check="4 ≠ 0 → set", en="Bit 2 is set.", hi="Bit 2 set hai.")]
r = [step(arrays=[arr(list("1101"), "n", hl=[1])], check="n >> 2", en="Shift bit 2 to the end.", hi="Bit 2 ko end pe shift.", title="shift"),
     step(arrays=[arr(list("0011"), "n >> 2", ok=[3])], vars={"answer": "true"}, final=True, check="3 & 1 = 1", en="Set.", hi="Set.")]
DRY = {"brute": {"input": "n = 13, k = 2", "steps": b}, "leftShift": {"input": "n = 13, k = 2", "steps": l}, "rightShift": {"input": "n = 13, k = 2", "steps": r}}
