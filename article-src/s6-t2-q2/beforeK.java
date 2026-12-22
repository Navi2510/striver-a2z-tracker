class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node insertBeforeK(Node head, int val, int k) {
        if (k == 1) {   // k = 1 → head se pehle
            Node node = new Node(val);
            node.next = head;
            if (head != null) head.prev = node;
            return node;
        }
        Node temp = head;
        int cnt = 1;
        while (cnt < k) { temp = temp.next; cnt++; }   // Step 1: k-th node tak
        Node back = temp.prev;   // Step 2: uske pehle wala
        Node node = new Node(val);
        node.prev = back; node.next = temp;   // Step 3: naye node ke links
        back.next = node; temp.prev = node;   // Step 4: neighbours update
        return head;
    }
}
