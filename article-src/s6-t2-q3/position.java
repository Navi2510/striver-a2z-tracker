class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    // delete the k-th node (1-based, 1 <= k <= length)
    public Node deleteK(Node head, int k) {
        Node temp = head;
        int cnt = 1;
        while (cnt < k) { temp = temp.next; cnt++; }   // temp = k-th node
        Node back = temp.prev, front = temp.next;
        if (back == null && front == null) return null;    // only node
        if (back == null) { front.prev = null; return front; }   // it was the head
        if (front == null) { back.next = null; return head; }    // it was the tail
        back.next = front;                        // bypass temp in both directions
        front.prev = back;
        return head;
    }
}
