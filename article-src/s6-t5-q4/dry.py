from dryhelp import step, ll, arr
b = [step(arrays=[ll([1, 2, 3], name="original"), arr(["1→1'", "2→2'", "3→3'"], "map", ok=[0, 1, 2])], check="pass 1: create copies", en="Every copy exists now.", hi="Ab har copy hai.", title="create"),
     step(arrays=[ll([1, 2, 3], name="copy (1' 2' 3')", ok=[0, 1, 2]), arr(["1'→3'", "2'→1'", "3'→null"], "random")], check="next = map[t.next], random = map[t.random]", en="Wire copies to copies.", hi="Copies ko copies se wire.", title="wire"),
     step(arrays=[ll([1, 2, 3], name="copy")], final=True, en="Deep copy done.", hi="Deep copy ho gayi.")]
o = [step(arrays=[ll(["1", "1'", "2", "2'", "3", "3'"], name="interleaved", ok=[1, 3, 5])], check="pass 1: insert copy after each original", en="A → A' → B → B' …", hi="A → A' → B → B' …", title="interleave"),
     step(arrays=[ll(["1", "1'", "2", "2'", "3", "3'"], name="interleaved", ptr={"temp": 0}, ok=[1]), arr(["1'.random = 1.random.next = 3'"], "set")], check="1.random = 3 → 3.next = 3'", en="Copy's random via .next.", hi=".next se copy ka random.", title="random 1"),
     step(arrays=[ll(["1", "1'", "2", "2'", "3", "3'"], name="interleaved", ptr={"temp": 2}, ok=[3]), arr(["2'.random = 1.next = 1'"], "set")], check="2.random = 1 → 1'", en="Same rule.", hi="Same rule.", title="random 2"),
     step(arrays=[ll(["1", "1'", "2", "2'", "3", "3'"], name="interleaved", ptr={"temp": 4}, ok=[5]), arr(["3'.random = null"], "set")], check="3.random = null", en="null stays null.", hi="null null hi.", title="random 3"),
     step(arrays=[ll(["1", "2", "3"], name="original (restored)"), ll(["1'", "2'", "3'"], name="copy", ok=[0, 1, 2])], check="pass 3: unzip", en="Separate the lists.", hi="Lists alag karo.", title="unzip"),
     step(arrays=[ll(["1'", "2'", "3'"], name="copy")], final=True, en="Deep copy, O(1) extra.", hi="Deep copy, O(1) extra.")]
DRY = {"brute": {"input": "1 → 2 → 3, random: 1→3, 2→1, 3→null", "steps": b}, "optimal": {"input": "1 → 2 → 3, random: 1→3, 2→1, 3→null", "steps": o}}
