class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node deleteHead(Node head) {
        if (head == null || head.next == null) return null;   // 0/1 node → khaali

        Node newHead = head.next;   // Step 1: dusra node naya head
        newHead.prev = null;        // uske peeche kuch nahi
        head.next = null;           // purana head alag/free
        return newHead;
    }
}
