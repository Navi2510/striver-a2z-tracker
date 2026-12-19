class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    // delete the given node (it is never the head)
    public void deleteNode(Node node) {
        Node back = node.prev, front = node.next;
        back.next = front;
        if (front != null) front.prev = back;     // it may be the tail
        node.next = node.prev = null;
    }
}
