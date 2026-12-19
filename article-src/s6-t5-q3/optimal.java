class Node {
    int data;
    Node next, child;
    Node(int data) { this.data = data; }
}

class Solution {
    // merge two sorted child-lists into one sorted child-list
    private Node merge(Node a, Node b) {
        Node dummy = new Node(-1), t = dummy;
        while (a != null && b != null) {
            if (a.data <= b.data) { t.child = a; a = a.child; }
            else { t.child = b; b = b.child; }
            t = t.child;
            t.next = null;                        // flattened list uses only child
        }
        t.child = (a != null) ? a : b;
        return dummy.child;
    }

    public Node flatten(Node root) {
        if (root == null || root.next == null) return root;
        Node mergedRest = flatten(root.next);     // flatten everything to the right first
        root.next = null;
        return merge(root, mergedRest);           // then merge this column into it
    }
}
