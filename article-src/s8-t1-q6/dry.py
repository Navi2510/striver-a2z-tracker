from dryhelp import step, arr
u = [step(arrays=[arr(list("1100"), "n = 12", hl=[1]), arr(list("1011"), "n − 1 = 11")], check="lowest 1 (bit 2) and zeros below flipped", en="Look at n − 1.", hi="n − 1 dekho.", title="n − 1"),
     step(arrays=[arr(list("1000"), "n & (n−1) = 8", ok=[0])], final=True, check="12 & 11 = 8", en="Lowest set bit cleared.", hi="Lowest set bit clear.")]
s = [step(arrays=[arr(list("1100"), "n = 12", hl=[3]), arr(list("1101"), "n + 1 = 13")], check="lowest 0 (bit 0) became 1", en="Look at n + 1.", hi="n + 1 dekho.", title="n + 1"),
     step(arrays=[arr(list("1101"), "n | (n+1) = 13", ok=[3])], final=True, check="12 | 13 = 13", en="Lowest unset bit set.", hi="Lowest unset bit set.")]
DRY = {"unset": {"input": "n = 12", "steps": u}, "set": {"input": "n = 12", "steps": s}}
