from dryhelp import step, ll
o = [step(arrays=[ll([1, 2, 3, 4, 5], ptr={"temp": 0, "kth": 1}, hl=[0, 1])], check="group 1: temp = 1, kth = 2", en="Find the group.", hi="Group dhundho.", title="group 1"),
     step(arrays=[ll([1, 2], name="group"), ll([3, 4, 5], name="nextGroup")], check="nextGroup = 3; kth.next = null", en="Cut it off.", hi="Alag karo.", title="cut"),
     step(arrays=[ll([2, 1], name="reversed", ptr={"kth/head": 0, "temp/prevLast": 1}, ok=[0, 1]), ll([3, 4, 5], name="nextGroup")], check="reverse; head = kth = 2; prevLast = 1", en="First group gives the new head.", hi="Pehla group naya head deta.", title="reverse 1"),
     step(arrays=[ll([2, 1], name="done", ptr={"prevLast": 1}), ll([3, 4], name="group", ptr={"temp": 0, "kth": 1}, hl=[0, 1]), ll([5], name="nextGroup")], check="group 2: temp = 3, kth = 4; cut", en="Second group.", hi="Doosra group.", title="group 2"),
     step(arrays=[ll([2, 1, 4, 3], ptr={"prevLast": 3}, ok=[2, 3]), ll([5], name="nextGroup")], check="reverse; prevLast(1).next = 4; prevLast = 3", en="Hook to the previous tail.", hi="Pichhle tail se jodo.", title="reverse 2"),
     step(arrays=[ll([2, 1, 4, 3, 5], ptr={"prevLast": 3, "temp": 4}, dim=[4])], check="kthNode(5, 2) = null → prevLast.next = 5; stop", en="Short group stays.", hi="Chhota group waise hi.", title="tail"),
     step(arrays=[ll([2, 1, 4, 3, 5])], final=True, en="2 → 1 → 4 → 3 → 5", hi="2 → 1 → 4 → 3 → 5")]
DRY = {"optimal": {"input": "1 → 2 → 3 → 4 → 5, k = 2", "steps": o}}
