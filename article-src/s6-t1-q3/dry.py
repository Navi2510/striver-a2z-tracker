from dryhelp import step, ll
A = [1, 2, 3, 4]
h = [step(arrays=[ll(A, ptr={"head": 0}, hl=[0])], check="head = head.next", en="The second node becomes the head.", hi="Doosra node head ban jaata.", title="deleteHead"),
     step(arrays=[ll(A[1:], ptr={"head": 0})], vars={"answer": "2 → 3 → 4"}, final=True, en="Old head is unreachable (Java GC frees it; C++ deletes it).", hi="Purana head unreachable (Java GC free karta; C++ delete karta).")]
t = [step(arrays=[ll(A, ptr={"temp": i}, hl=[i])], check=("temp.next.next != null → move" if i < 2 else "temp.next.next == null → temp is second-last"), en="Stop at the second-last node.", hi="Second-last node pe ruko.", title=f"temp at index {i}") for i in range(3)]
t += [step(arrays=[ll(A[:3], ptr={"temp": 2}, ok=[2])], check="temp.next = null", en="Cut the last node off.", hi="Last node kaat do.", title="cut"),
      step(arrays=[ll(A[:3])], vars={"answer": "1 → 2 → 3"}, final=True, en="Done.", hi="Ho gaya.")]
p = [step(arrays=[ll(A, ptr={"prev": 0, "temp": 1}, hl=[1])], vars={"cnt": 2}, check="cnt = 2 ≠ k = 3", en="Walk with prev one step behind temp.", hi="prev ko temp se ek step peeche rakh ke chalo.", title="deleteK(k = 3)"),
     step(arrays=[ll(A, ptr={"prev": 1, "temp": 2}, hl=[2])], vars={"cnt": 3}, check="cnt = 3 = k → prev.next = temp.next", en="Skip over temp.", hi="temp ke upar se skip karo.", title="cnt = 3"),
     step(arrays=[ll([1, 2, 4], ptr={"prev": 1}, ok=[2])], vars={"answer": "1 → 2 → 4"}, final=True, en="Node 3 removed.", hi="Node 3 hat gaya.")]
v = [step(arrays=[ll(A, ptr={"prev": 0, "temp": 1}, hl=[1])], check="temp.val = 2 ≠ 3", en="Compare and move.", hi="Compare karke aage.", title="deleteValue(x = 3)"),
     step(arrays=[ll(A, ptr={"prev": 1, "temp": 2}, hl=[2])], check="temp.val = 3 ✅ → prev.next = temp.next", en="Found: unlink it.", hi="Mila: unlink karo.", title="found"),
     step(arrays=[ll([1, 2, 4])], vars={"answer": "1 → 2 → 4"}, final=True, en="Done.", hi="Ho gaya.")]
g = [step(arrays=[ll([4, 5, 1, 9], ptr={"node": 1}, hl=[1, 2])], check="no access to the node before 5!", en="We cannot reach the previous node, so we cannot unlink 5 directly.", hi="Pichle node tak pahunch nahi sakte, to 5 ko seedha unlink nahi kar sakte.", title="deleteNode(5)"),
     step(arrays=[ll([4, 1, 1, 9], ptr={"node": 1}, ok=[1])], check="node.val = node.next.val (1)", en="Copy the next value into this node.", hi="Next value is node me copy karo.", title="copy"),
     step(arrays=[ll([4, 1, 9], ptr={"node": 1}, ok=[1])], check="node.next = node.next.next", en="Delete the next node instead.", hi="Uski jagah next node delete karo.", title="skip"),
     step(arrays=[ll([4, 1, 9])], vars={"answer": "4 → 1 → 9"}, final=True, en="Looks exactly like 5 was deleted.", hi="Bilkul aisa lagta jaise 5 delete hua.")]
DRY = {"head": {"input": "1 → 2 → 3 → 4", "steps": h}, "tail": {"input": "1 → 2 → 3 → 4", "steps": t}, "position": {"input": "1 → 2 → 3 → 4, k = 3", "steps": p},
       "value": {"input": "1 → 2 → 3 → 4, x = 3", "steps": v}, "givenNode": {"input": "4 → 5 → 1 → 9, node = 5", "steps": g}}
