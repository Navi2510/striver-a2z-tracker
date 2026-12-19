class Node {
    int val;
    Node next, random;
    Node(int val) { this.val = val; }
}

class Solution {
    public Node copyRandomList(Node head) {
        // 1. insert each copy right after its original: A -> A' -> B -> B' ...
        for (Node t = head; t != null; t = t.next.next) {
            Node c = new Node(t.val);
            c.next = t.next;
            t.next = c;
        }
        // 2. copy's random = original's random's copy (the node right after it)
        for (Node t = head; t != null; t = t.next.next)
            t.next.random = (t.random != null) ? t.random.next : null;
        // 3. separate the two lists
        Node dummy = new Node(-1), res = dummy;
        for (Node t = head; t != null; t = t.next) {
            res.next = t.next;
            res = res.next;
            t.next = t.next.next;                 // restore the original list
        }
        return dummy.next;
    }
}
