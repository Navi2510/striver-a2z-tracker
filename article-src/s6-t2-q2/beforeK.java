class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    // insert val before the k-th node (1-based, 1 <= k <= length)
    public Node insertBeforeK(Node head, int val, int k) {
        if (k == 1) {
            Node node = new Node(val);
            node.next = head;
            if (head != null) head.prev = node;
            return node;
        }
        Node temp = head;
        int cnt = 1;
        while (cnt < k) { temp = temp.next; cnt++; }   // temp = k-th node
        Node back = temp.prev;
        Node node = new Node(val);
        node.prev = back; node.next = temp;
        back.next = node; temp.prev = node;
        return head;
    }
}
