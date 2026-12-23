class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node deleteK(Node head, int k) {
        Node temp = head;
        int cnt = 1;

        while (cnt < k) {   // Step 1: k-th node tak
            temp = temp.next;
            cnt++;
        }

        Node back = temp.prev, front = temp.next;         // Step 2: aage aur peeche wale
        if (back == null && front == null) return null;   // akela node
        if (back == null) {                               // head tha
            front.prev = null;
            return front;
        }

        if (front == null) {   // tail tha
            back.next = null;
            return head;
        }

        back.next = front;   // Step 3: dono taraf se temp ko bypass
        front.prev = back;
        return head;
    }
}
