import java.util.*;
class Node {
    int val;
    Node next, random;
    Node(int val) {
        this.val = val;
    }
}

class Solution {
    public Node copyRandomList(Node head) {
        Map<Node, Node> copy = new HashMap<>();

        // Step 1: har original ki copy map me
        for (Node t = head; t != null; t = t.next) copy.put(t, new Node(t.val));
        for (Node t = head; t != null; t = t.next) {
            copy.get(t).next = copy.get(t.next);       // Step 2: copy ka next = next ki copy
            copy.get(t).random = copy.get(t.random);   // copy ka random = random ki copy
        }

        return copy.get(head);   // Step 3
    }
}
