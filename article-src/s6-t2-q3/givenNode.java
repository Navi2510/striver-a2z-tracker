class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public void deleteNode(Node node) {
        Node back = node.prev, front = node.next;   // Step 1: peeche aur aage wale

        back.next = front;                      // Step 2: peeche wala aage ko
        if (front != null) front.prev = back;   // aage wala (ho to) peeche ko
        node.next = node.prev = null;           // node alag/free
    }
}
