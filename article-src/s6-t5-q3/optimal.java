class Node {
    int data;
    Node next, child;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    private Node merge(Node a, Node b) {
        Node dummy = new Node(-1), temp = dummy;   // merge: dummy se
        while (a != null && b != null) {
            if (a.data <= b.data) {   // chhota node child pe jodo
                temp.child = a;
                a = a.child;
            } else {
                temp.child = b;
                b = b.child;
            }

            temp = temp.child;
            temp.next = null;   // flatten list sirf child use kare
        }

        temp.child = (a != null) ? a : b;   // bacha hua jodo
        return dummy.child;
    }

    public Node flatten(Node root) {
        if (root == null || root.next == null) return root;   // Step 1: base case: ek column

        Node mergedRest = flatten(root.next);   // Step 2: right wale sab pehle flatten
        root.next = null;                       // is column ka next kaato

        return merge(root, mergedRest);   // Step 3: is column ko merge karo
    }
}
