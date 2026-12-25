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
        Node h = root;
        while (h != null) {
            Node c = h;   // Step 1: har value collect
            while (c != null) {
                vals.add(c.data);
                c = c.child;
            }
            h = h.next;
        }

        Collections.sort(vals);   // Step 2: sort
        Node dummy = new Node(-1), temp = dummy;

        for (int v : vals) {   // Step 3: nayi child-list
            temp.child = new Node(v);
            temp = temp.child;
        }

        return dummy.child;
    }
}
