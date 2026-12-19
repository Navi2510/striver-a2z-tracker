class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node removeDuplicates(Node head) {
        Node temp = head;
        while (temp != null && temp.next != null) {
            Node nextNode = temp.next;
            while (nextNode != null && nextNode.data == temp.data) nextNode = nextNode.next;   // skip equal run
            temp.next = nextNode;                 // link temp to the next different value
            if (nextNode != null) nextNode.prev = temp;
            temp = temp.next;
        }
        return head;
    }
}
