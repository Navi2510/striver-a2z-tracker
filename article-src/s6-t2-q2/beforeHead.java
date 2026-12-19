class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node insertBeforeHead(Node head, int val) {
        Node node = new Node(val);
        node.next = head;
        if (head != null) head.prev = node;       // old head points back to the new node
        return node;
    }
}
