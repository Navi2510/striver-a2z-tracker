class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node deleteHead(Node head) {
        if (head == null || head.next == null) return null;
        Node newHead = head.next;
        newHead.prev = null;                      // new head has nothing before it
        head.next = null;                         // detach the old head
        return newHead;
    }
}
