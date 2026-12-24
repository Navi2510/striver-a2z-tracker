from dryhelp import step, arr
b = [step(arrays=[arr([5], "list")], check="insert 5", en="Empty list → [5].", hi="Khaali list → [5].", title="insert 5"),
     step(arrays=[arr([3, 5], "list", hl=[0])], check="3 < 5 → insert at index 0", en="Walk to the first bigger value.", hi="Pehli badi value tak chalo.", title="insert 3"),
     step(arrays=[arr([3, 5, 8], "list", hl=[2])], check="8 goes to the end", en="All smaller → end.", hi="Sab chhote → end.", title="insert 8"),
     step(arrays=[arr([3, 5, 8], "list", ok=[0])], vars={"getMin": 3}, en="Min = first element.", hi="Min = pehla element.", title="getMin"),
     step(arrays=[arr([5, 8], "list")], vars={"extractMin": 3}, check="remove index 0, shift left", en="Shift costs O(n).", hi="Shift O(n).", title="extractMin"),
     step(vars={"outputs": "3, 3, 5, 2"}, final=True, en="Matches the expected output.", hi="Expected output se match.")]
o = [step(arrays=[arr([5], "heap")], check="insert 5 at index 0", en="First value is the root.", hi="Pehli value root.", title="insert 5"),
     step(arrays=[arr([5, 3], "heap", hl=[1, 0])], check="3 at index 1, parent index 0 is 5 > 3 → swap", en="Bubble up.", hi="Upar chadhao.", title="insert 3"),
     step(arrays=[arr([3, 5], "heap", ok=[0])], check="3 is the root now", en="Stop at the root.", hi="Root pe stop.", title="after swap"),
     step(arrays=[arr([3, 5, 8], "heap", hl=[2])], check="8 at index 2, parent 3 < 8 → stays", en="No swap needed.", hi="Swap nahi.", title="insert 8"),
     step(arrays=[arr([3, 5, 8], "heap", ok=[0])], vars={"getMin": 3}, en="Root is the minimum.", hi="Root = minimum.", title="getMin"),
     step(arrays=[arr([8, 5], "heap", hl=[0])], vars={"answer": 3}, check="take 3, move last (8) to the root", en="Now sink 8.", hi="Ab 8 neeche utaaro.", title="extractMin"),
     step(arrays=[arr([5, 8], "heap", ok=[0])], check="child 5 < 8 → swap; 8 has no children → stop", en="Heap repaired.", hi="Heap theek.", title="sink"),
     step(vars={"outputs": "3, 3, 5, 2"}, final=True, en="getMin → 5, size → 2.", hi="getMin → 5, size → 2.")]
DRY = {"brute": {"input": "insert 5, 3, 8; getMin; extractMin; getMin; size", "steps": b}, "optimal": {"input": "insert 5, 3, 8; getMin; extractMin; getMin; size", "steps": o}}
