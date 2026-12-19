from dryhelp import rec, ll
r = [rec(["rev(1)"], extra=[ll([1, 2, 3], hl=[0])], en="Reverse everything after 1 first.", hi="Pehle 1 ke baad sab reverse karo.", title="call 1"),
     rec(["rev(1)", "rev(2)"], extra=[ll([1, 2, 3], hl=[1])], en="Then after 2.", hi="Phir 2 ke baad.", title="call 2"),
     rec(["rev(1)", "rev(2)", "rev(3)"], extra=[ll([1, 2, 3], ok=[2])], check="3.next == null → return 3", en="Base case: newHead = 3.", hi="Base case: newHead = 3.", title="base"),
     rec(["rev(1)", "rev(2)"], extra=[ll([3, 2], name="reversed"), ll([1], name="still attached")], vars={"newHead": 3}, check="2.next(=3).next = 2; 2.next = null", en="Hang 2 after 3.", hi="2 ko 3 ke baad latkao.", title="fix 2"),
     rec(["rev(1)"], extra=[ll([3, 2, 1], name="reversed", ok=[2])], vars={"newHead": 3}, check="1.next(=2).next = 1; 1.next = null", en="Hang 1 after 2.", hi="1 ko 2 ke baad latkao.", title="fix 1"),
     rec([], extra=[ll([3, 2, 1])], vars={"answer": "3 → 2 → 1"}, final=True, en="newHead 3 returned all the way up.", hi="newHead 3 poora upar tak return.")]
DRY = {"optimal": {"input": "1 → 2 → 3", "steps": r}}
