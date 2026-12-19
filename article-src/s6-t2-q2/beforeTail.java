class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node insertBeforeTail(Node head, int val) {
        if (head == null) return new Node(val);
        if (head.next == null) {                  // single node: insert before head
            Node node = new Node(val);
            node.next = head;
            head.prev = node;
            return node;
        }
        Node tail = head;
        while (tail.next != null) tail = tail.next;
        Node back = tail.prev;                    // node before the tail
        Node node = new Node(val);
        node.prev = back; node.next = tail;       // 1. new node's links
        back.next = node; tail.prev = node;       // 2. neighbours point to it
        return head;
    }
}
