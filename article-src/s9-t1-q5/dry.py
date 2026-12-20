from dryhelp import step, ll
o = [step(arrays=[ll([10], ptr={"head": 0})], vars={"size": 1}, check="push 10", en="First node.", hi="Pehla node.", title="push 10"),
     step(arrays=[ll([20, 10], ptr={"head": 0}, ok=[0])], vars={"size": 2}, changed=["size"], check="push 20 → new node before head", en="New head.", hi="Naya head.", title="push 20"),
     step(arrays=[ll([30, 20, 10], ptr={"head": 0}, ok=[0])], vars={"size": 3}, changed=["size"], check="push 30", en="New head.", hi="Naya head.", title="push 30"),
     step(arrays=[ll([20, 10], ptr={"head": 0})], vars={"pop()": 30, "size": 2}, changed=["size"], final=True, check="pop → head = head.next", en="LIFO.", hi="LIFO.")]
DRY = {"linkedList": {"input": "push 10, 20, 30, pop", "steps": o}}
