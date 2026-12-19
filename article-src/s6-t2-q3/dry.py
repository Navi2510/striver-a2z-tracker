from dryhelp import step, ll
A = [1, 2, 3, 4]
d = lambda v, **k: ll(v, link="d", **k)
h = [step(arrays=[d(A, ptr={"prev": 0}, dim=[0])], check="prev = head; head = head.next", en="Move head to 2.", hi="Head ko 2 pe le jao.", title="move head"),
     step(arrays=[d([2, 3, 4], ptr={"head": 0})], check="head.prev = null; prev.next = null", en="Cut 1 off both ways.", hi="1 ko dono taraf se kaato.", title="cut"),
     step(arrays=[d([2, 3, 4])], final=True, en="2 ⇄ 3 ⇄ 4", hi="2 ⇄ 3 ⇄ 4")]
t = [step(arrays=[d(A, ptr={"tail": 3, "newTail": 2}, dim=[3])], check="walk to the tail; newTail = tail.prev", en="Find the tail.", hi="Tail dhundho.", title="find tail"),
     step(arrays=[d([1, 2, 3], ptr={"newTail": 2})], check="newTail.next = null; tail.prev = null", en="3 is the new tail.", hi="3 naya tail.", title="cut"),
     step(arrays=[d([1, 2, 3])], final=True, en="1 ⇄ 2 ⇄ 3", hi="1 ⇄ 2 ⇄ 3")]
p = [step(arrays=[d(A, ptr={"temp": 2}, hl=[2])], vars={"cnt": 3}, check="reached k = 3; prev = 2, front = 4", en="temp is the k-th node.", hi="temp k-th node hai.", title="find k"),
     step(arrays=[d(A, ptr={"prev": 1, "temp": 2, "front": 3}, dim=[2])], check="both prev and front exist → middle node", en="Neither head nor tail.", hi="Na head na tail.", title="which case?"),
     step(arrays=[d([1, 2, 4], ptr={"prev": 1, "front": 2})], check="prev.next = front; front.prev = prev", en="Skip 3 in both directions.", hi="3 ko dono directions me skip karo.", title="skip"),
     step(arrays=[d([1, 2, 4])], final=True, en="1 ⇄ 2 ⇄ 4", hi="1 ⇄ 2 ⇄ 4")]
g = [step(arrays=[d(A, ptr={"prev": 1, "node": 2, "front": 3}, dim=[2])], check="prev = node.prev; front = node.next", en="Both neighbours known in O(1).", hi="Dono neighbours O(1) me pata.", title="neighbours"),
     step(arrays=[d([1, 2, 4], ptr={"prev": 1, "front": 2})], check="prev.next = front; front.prev = prev", en="Unlink node 3.", hi="Node 3 ko unlink karo.", title="unlink"),
     step(arrays=[d([1, 2, 4])], final=True, en="1 ⇄ 2 ⇄ 4", hi="1 ⇄ 2 ⇄ 4")]
DRY = {"head": {"input": "1 ⇄ 2 ⇄ 3 ⇄ 4", "steps": h}, "tail": {"input": "1 ⇄ 2 ⇄ 3 ⇄ 4", "steps": t},
       "position": {"input": "1 ⇄ 2 ⇄ 3 ⇄ 4, k = 3", "steps": p}, "givenNode": {"input": "1 ⇄ 2 ⇄ 3 ⇄ 4, node = 3", "steps": g}}
