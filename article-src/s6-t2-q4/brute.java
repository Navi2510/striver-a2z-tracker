import java.util.*;
class Node {
    int data;
    Node next, prev;
    Node(int data) { this.data = data; }
}

class Solution {
    public Node reverseDLL(Node head) {
        Deque<Integer> st = new ArrayDeque<>();
        for (Node t = head; t != null; t = t.next) st.push(t.data);   // 1st pass: push values
        for (Node t = head; t != null; t = t.next) t.data = st.pop(); // 2nd pass: pop in reverse
        return head;
    }
}
