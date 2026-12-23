class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node deleteTail(Node head) {
        if (head == null || head.next == null) return null;
        Node tail = head;

        while (tail.next != null) tail = tail.next;   // Step 1: tail tak
        Node back = tail.prev;

        back.next = null;   // Step 2: second-last ab last
        tail.prev = null;   // tail alag/free
        return head;
    }
}
