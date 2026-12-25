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
        Node temp = head;
        while (temp != null) {
            Node c = new Node(temp.val);
            c.next = temp.next;
            temp.next = c;
            temp = temp.next.next;
        }

        temp = head;
        while (temp != null) {
            temp.next.random = (temp.random != null) ? temp.random.next : null;   // Step 2: copy.random = original.random ki copy (uske baad wala node)
            temp = temp.next.next;
        }

        Node dummy = new Node(-1), res = dummy;   // Step 3: dono lists alag karo
        temp = head;
        while (temp != null) {
            res.next = temp.next;   // copy answer me
            res = res.next;
            temp.next = temp.next.next;   // original list wapas
            temp = temp.next;
        }

        return dummy.next;
    }
}
