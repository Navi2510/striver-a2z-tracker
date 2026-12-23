import java.util.*;
class Node {
    int data;
    Node next, child;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node flatten(Node root) {
        List<Integer> vals = new ArrayList<>();
        for (Node h = root; h != null; h = h.next)

            for (Node c = h; c != null; c = c.child) vals.add(c.data);   // Step 1: har value collect

        Collections.sort(vals);   // Step 2: sort
        Node dummy = new Node(-1), t = dummy;

        for (int v : vals) {   // Step 3: nayi child-list
            t.child = new Node(v);
            t = t.child;
        }

        return dummy.child;
    }
}
