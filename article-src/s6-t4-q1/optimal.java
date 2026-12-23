class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node deleteAllOccurrences(Node head, int key) {
        Node temp = head;

        while (temp != null) {           // Step 1: har node
            Node nextNode = temp.next;   // unlink se pehle aage ka raasta save

            if (temp.data == key) {                                  // Step 2: key mila → hatao
                if (temp == head) head = temp.next;                  // head tha → head aage
                if (temp.prev != null) temp.prev.next = temp.next;   // peeche wala aage ko
                if (temp.next != null) temp.next.prev = temp.prev;   // aage wala peeche ko
                temp.next = temp.prev = null;
            }

            temp = nextNode;   // Step 3: aage
        }

        return head;
    }
}
