class Node {
    int val;
    Node next, random;
    Node(int val) {
        this.val = val;
    }
}

class Solution {
    public Node copyRandomList(Node head) {
        // Step 1: har original ke baad uski copy: A → A' → B → B'
        for (Node t = head; t != null; t = t.next.next) {
            Node c = new Node(t.val);
            c.next = t.next;
            t.next = c;
        }

        for (Node t = head; t != null; t = t.next.next)

            t.next.random = (t.random != null) ? t.random.next : null;   // Step 2: copy.random = original.random ki copy (uske baad wala node)

        Node dummy = new Node(-1), res = dummy;   // Step 3: dono lists alag karo
        for (Node t = head; t != null; t = t.next) {
            res.next = t.next;   // copy answer me
            res = res.next;
            t.next = t.next.next;   // original list wapas
        }

        return dummy.next;
    }
}
