class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    // insert val before the given node (which is never the head)
    public void insertBeforeNode(Node node, int val) {
        Node back = node.prev;
        Node nn = new Node(val);
        nn.prev = back; nn.next = node;
        back.next = nn; node.prev = nn;
    }
}
