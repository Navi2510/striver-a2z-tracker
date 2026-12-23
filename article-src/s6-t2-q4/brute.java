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

        for (Node t = head; t != null; t = t.next) st.push(t.data);   // Step 1: pehle pass me values stack me

        for (Node t = head; t != null; t = t.next) t.data = st.pop();   // Step 2: dusre pass me ulti values likho
        return head;
    }
}
