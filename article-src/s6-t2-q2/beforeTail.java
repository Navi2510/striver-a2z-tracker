class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node insertBeforeTail(Node head, int val) {
        if (head == null) return new Node(val);
        if (head.next == null) {   // ek hi node → head se pehle
            Node node = new Node(val);
            node.next = head;
            head.prev = node;
            return node;
        }

        Node tail = head;

        while (tail.next != null) tail = tail.next;   // Step 1: tail tak chalo

        Node back = tail.prev;   // Step 2: tail se pehle wala
        Node node = new Node(val);

        node.prev = back;   // Step 3: naye node ke dono links
        node.next = tail;

        back.next = node;   // Step 4: neighbours naye node ko point karein
        tail.prev = node;
        return head;
    }
}
