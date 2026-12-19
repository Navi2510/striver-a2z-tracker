import java.util.*;
class Node {
    int data;
    Node next, child;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node flatten(Node root) {
        List<Integer> vals = new ArrayList<>();
        for (Node h = root; h != null; h = h.next)
            for (Node c = h; c != null; c = c.child) vals.add(c.data);   // collect every value
        Collections.sort(vals);
        Node dummy = new Node(-1), t = dummy;
        for (int v : vals) { t.child = new Node(v); t = t.child; }       // one vertical list
        return dummy.child;
    }
}
