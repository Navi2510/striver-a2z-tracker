import java.util.*;
class Node {
    int data;
    Node next, prev;
    Node(int data) {
        this.data = data;
    }
}

class Solution {
    public Node reverseDLL(Node head) {
        Deque<Integer> st = new ArrayDeque<>();

        Node temp = head;   // Step 1: pehle pass me values stack me
        while (temp != null) {
            st.push(temp.data);
            temp = temp.next;
        }

        temp = head;   // Step 2: dusre pass me ulti values likho
        while (temp != null) {
            temp.data = st.pop();
            temp = temp.next;
        }
        return head;
    }
}
