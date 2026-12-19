from dryhelp import step, ll
A = [1, 2, 3]
h = [step(arrays=[ll(A, ptr={"head": 0})], check="new node 9; node.next = head", en="Point the new node at the old head.", hi="Naye node ko purane head pe point karo.", title="insertHead(9)"),
     step(arrays=[ll([9] + A, ptr={"head": 0}, ok=[0])], vars={"answer": "9 → 1 → 2 → 3"}, final=True, en="The new node is the head.", hi="Naya node hi head hai.")]
t = [step(arrays=[ll(A, ptr={"temp": i}, hl=[i])], check=("temp.next != null → move" if i < 2 else "temp.next == null → last node"), en="Walk to the last node.", hi="Last node tak chalo.", title=f"temp at index {i}") for i in range(3)]
t.append(step(arrays=[ll(A + [9], ptr={"temp": 2}, ok=[3])], check="temp.next = new node", en="Attach after the last node.", hi="Last node ke baad attach karo.", title="link"))
t.append(step(arrays=[ll(A + [9])], vars={"answer": "1 → 2 → 3 → 9"}, final=True, en="Head unchanged.", hi="Head same."))
p = [step(arrays=[ll(A, ptr={"temp": 0}, hl=[0])], vars={"cnt": 1}, check="cnt = 1 ≠ k − 1 = 2", en="Count nodes while walking.", hi="Chalte hue nodes count karo.", title="insertAtK(9, k = 3)"),
     step(arrays=[ll(A, ptr={"temp": 1}, hl=[1])], vars={"cnt": 2}, check="cnt = 2 = k − 1 → temp is just before position 3", en="Stop here.", hi="Yahin ruko.", title="cnt = 2"),
     step(arrays=[ll([1, 2, 9, 3], ptr={"temp": 1}, ok=[2])], check="node.next = temp.next; temp.next = node", en="Order matters: first point the new node forward, then link temp to it.", hi="Order matter karta: pehle naye node ko aage point karo, phir temp ko usse link karo.", title="link"),
     step(arrays=[ll([1, 2, 9, 3], ok=[2])], vars={"answer": "1 → 2 → 9 → 3"}, final=True, en="9 is now the 3rd node.", hi="9 ab 3rd node hai.")]
v = [step(arrays=[ll(A, ptr={"temp": 0}, hl=[1])], check="temp.next.val = 2 ≠ 3", en="Look one node ahead.", hi="Ek node aage dekho.", title="insertBeforeValue(9, x = 3)"),
     step(arrays=[ll(A, ptr={"temp": 1}, hl=[2])], check="temp.next.val = 3 ✅", en="temp is just before 3.", hi="temp, 3 ke just pehle hai.", title="temp at 2"),
     step(arrays=[ll([1, 2, 9, 3], ok=[2])], vars={"answer": "1 → 2 → 9 → 3"}, final=True, en="Linked in between.", hi="Beech me link ho gaya.")]
DRY = {"head": {"input": "list = 1 → 2 → 3, val = 9", "steps": h}, "tail": {"input": "list = 1 → 2 → 3, val = 9", "steps": t},
       "position": {"input": "list = 1 → 2 → 3, val = 9, k = 3", "steps": p}, "beforeValue": {"input": "list = 1 → 2 → 3, val = 9, x = 3", "steps": v}}
