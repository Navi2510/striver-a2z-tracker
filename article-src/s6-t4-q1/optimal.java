class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node deleteAllOccurrences(Node head, int key) {
        Node temp = head;
        while (temp != null) {
            Node nextNode = temp.next;            // save before unlinking
            if (temp.data == key) {
                if (temp == head) head = temp.next;          // deleting the head
                if (temp.prev != null) temp.prev.next = temp.next;
                if (temp.next != null) temp.next.prev = temp.prev;
                temp.next = temp.prev = null;
            }
            temp = nextNode;
        }
        return head;
    }
}
