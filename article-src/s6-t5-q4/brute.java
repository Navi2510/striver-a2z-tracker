import java.util.*;
class Node {
    int val;
    Node next, random;
    Node(int val) { this.val = val; }
}

class Solution {
    public Node copyRandomList(Node head) {
        Map<Node, Node> copy = new HashMap<>();   // original -> its copy
        for (Node t = head; t != null; t = t.next) copy.put(t, new Node(t.val));
        for (Node t = head; t != null; t = t.next) {
            copy.get(t).next = copy.get(t.next);  // get(null) gives null
            copy.get(t).random = copy.get(t.random);
        }
        return copy.get(head);
    }
}
