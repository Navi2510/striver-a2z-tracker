from dryhelp import step, ll
A = [1, 2, 3]
d = lambda v, **k: ll(v, link="d", **k)
bh = [step(arrays=[d(A, ptr={"head": 0})], check="node = Node(9); node.next = head", en="New node points to the old head.", hi="Naya node purane head ko point karta.", title="create"),
      step(arrays=[d([9] + A, ptr={"head": 0}, ok=[0])], check="head.prev = node; head = node", en="Old head points back to it; it becomes head.", hi="Purana head usko wapas point karta; wo head ban jaata.", title="link"),
      step(arrays=[d([9] + A, ptr={"head": 0})], final=True, en="9 ⇄ 1 ⇄ 2 ⇄ 3", hi="9 ⇄ 1 ⇄ 2 ⇄ 3")]
bt = [step(arrays=[d(A, ptr={"tail": 2})], check="walk to the tail (3); prev = tail.prev (2)", en="Find the tail and its prev.", hi="Tail aur uska prev dhundho.", title="find tail"),
      step(arrays=[d([1, 2, 9, 3], ptr={"prev": 1, "tail": 3}, ok=[2])], check="node(9, next=tail, prev=prev); prev.next = node; tail.prev = node", en="Fit 9 between 2 and 3.", hi="9 ko 2 aur 3 ke beech fit karo.", title="link"),
      step(arrays=[d([1, 2, 9, 3])], final=True, en="1 ⇄ 2 ⇄ 9 ⇄ 3", hi="1 ⇄ 2 ⇄ 9 ⇄ 3")]
bk = [step(arrays=[d(A, ptr={"temp": 0}, hl=[0])], vars={"cnt": 1}, check="cnt 1 ≠ 2 → move", en="Walk to the 2nd node.", hi="2nd node tak chalo.", title="walk"),
      step(arrays=[d(A, ptr={"temp": 1}, hl=[1])], vars={"cnt": 2}, changed=["cnt"], check="cnt == k → stop; prev = temp.prev (1)", en="temp is the k-th node.", hi="temp k-th node hai.", title="found k"),
      step(arrays=[d([1, 9, 2, 3], ptr={"prev": 0, "temp": 2}, ok=[1])], check="node(9, temp, prev); prev.next = node; temp.prev = node", en="9 goes before node 2.", hi="9 node 2 ke pehle aata.", title="link"),
      step(arrays=[d([1, 9, 2, 3])], final=True, en="1 ⇄ 9 ⇄ 2 ⇄ 3", hi="1 ⇄ 9 ⇄ 2 ⇄ 3")]
bn = [step(arrays=[d(A, ptr={"node": 2, "prev": 1})], check="prev = node.prev (2)", en="We are given node 3; its prev is right there.", hi="Hume node 3 diya; uska prev wahin hai.", title="prev"),
      step(arrays=[d([1, 2, 9, 3], ptr={"prev": 1, "node": 3}, ok=[2])], check="nn(9, node, prev); prev.next = nn; node.prev = nn", en="O(1) — no walking.", hi="O(1) — chalna nahi pada.", title="link"),
      step(arrays=[d([1, 2, 9, 3])], final=True, en="1 ⇄ 2 ⇄ 9 ⇄ 3", hi="1 ⇄ 2 ⇄ 9 ⇄ 3")]
DRY = {"beforeHead": {"input": "1 ⇄ 2 ⇄ 3, val = 9", "steps": bh}, "beforeTail": {"input": "1 ⇄ 2 ⇄ 3, val = 9", "steps": bt},
       "beforeK": {"input": "1 ⇄ 2 ⇄ 3, val = 9, k = 2", "steps": bk}, "beforeNode": {"input": "1 ⇄ 2 ⇄ 3, val = 9, node = 3", "steps": bn}}
