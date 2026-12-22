class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node deleteK(Node head, int k) {
        Node temp = head;
        int cnt = 1;
        while (cnt < k) { temp = temp.next; cnt++; }   // Step 1: k-th node tak
        Node back = temp.prev, front = temp.next;   // Step 2: aage aur peeche wale
        if (back == null && front == null) return null;   // akela node
        if (back == null) { front.prev = null; return front; }   // head tha
        if (front == null) { back.next = null; return head; }   // tail tha
        back.next = front;   // Step 3: dono taraf se temp ko bypass
        front.prev = back;
        return head;
    }
}
