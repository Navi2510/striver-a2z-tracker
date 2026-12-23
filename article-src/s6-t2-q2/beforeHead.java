class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node insertBeforeHead(Node head, int val) {
        Node node = new Node(val);

        node.next = head;                     // Step 1: naya node head ko point kare
        if (head != null) head.prev = node;   // purana head peeche naye ko
        return node;                          // naya head
    }
}
