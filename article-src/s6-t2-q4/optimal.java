class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node reverseDLL(Node head) {
        if (head == null || head.next == null) return head;
        Node cur = head, last = null;
        while (cur != null) {
            last = cur.prev;                      // swap prev and next of cur
            cur.prev = cur.next;
            cur.next = last;
            cur = cur.prev;                       // old next is now in prev
        }
        return last.prev;                         // new head (the old tail)
    }
}
