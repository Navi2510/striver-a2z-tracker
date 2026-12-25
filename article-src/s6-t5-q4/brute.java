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
        Node temp = head;
        while (temp != null) {
            copy.put(temp, new Node(temp.val));
            temp = temp.next;
        }
        temp = head;
        while (temp != null) {
            copy.get(temp).next = copy.get(temp.next);       // Step 2: copy ka next = next ki copy
            copy.get(temp).random = copy.get(temp.random);   // copy ka random = random ki copy
            temp = temp.next;
        }

        return copy.get(head);   // Step 3
    }
}
