class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node removeDuplicates(Node head) {
        Node temp = head;

        while (temp != null && temp.next != null) {   // Step 1: har node
            Node nextNode = temp.next;

            // Step 2: equal values ka run skip
            while (nextNode != null && nextNode.data == temp.data) nextNode = nextNode.next;

            temp.next = nextNode;                         // Step 3: agli alag value se jodo
            if (nextNode != null) nextNode.prev = temp;   // peeche ka link bhi
            temp = temp.next;                             // aage
        }

        return head;
    }
}
