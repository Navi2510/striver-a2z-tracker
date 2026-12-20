from dryhelp import step, arr
b = [step(vars={"temp": 5, "a": 5, "b": 3}, check="temp = a", en="Save a.", hi="a save.", title="temp"),
     step(vars={"a": 3, "b": 3}, changed=["a"], check="a = b", en="Copy b.", hi="b copy.", title="a = b"),
     step(vars={"a": 3, "b": 5}, changed=["b"], final=True, check="b = temp", en="Swapped.", hi="Swap ho gaye.")]
o = [step(arrays=[arr(list("110"), "a = a^b = 6"), arr(list("011"), "b = 3")], check="101 ^ 011 = 110", en="a holds both.", hi="a me dono.", title="line 1"),
     step(arrays=[arr(list("110"), "a = 6"), arr(list("101"), "b = a^b = 5", ok=[0, 1, 2])], check="110 ^ 011 = 101", en="b gets old a.", hi="b ko purana a.", title="line 2"),
     step(arrays=[arr(list("011"), "a = a^b = 3", ok=[0, 1, 2]), arr(list("101"), "b = 5")], final=True, check="110 ^ 101 = 011", en="a gets old b.", hi="a ko purana b.")]
DRY = {"brute": {"input": "a = 5, b = 3", "steps": b}, "optimal": {"input": "a = 5, b = 3", "steps": o}}
