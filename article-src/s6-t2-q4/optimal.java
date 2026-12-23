class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node reverseDLL(Node head) {
        if (head == null || head.next == null) return head;   // 0/1 node → same
        Node cur = head, last = null;

        while (cur != null) {   // Step 1: har node pe
            last = cur.prev;    // prev aur next swap
            cur.prev = cur.next;
            cur.next = last;

            cur = cur.prev;   // Step 2: purana next ab prev me → aage
        }

        return last.prev;   // Step 3: naya head = purana tail
    }
}
