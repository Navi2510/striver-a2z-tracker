class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node deleteTail(Node head) {
        if (head == null || head.next == null) return null;
        Node tail = head;
        while (tail.next != null) tail = tail.next;
        Node back = tail.prev;
        back.next = null;                         // second-last becomes the last
        tail.prev = null;
        return head;
    }
}
