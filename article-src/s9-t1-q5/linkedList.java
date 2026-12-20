import java.util.*;

class LinkedStack {
    private static class Node {
        int data; Node next;
        Node(int d, Node n) { data = d; next = n; }
    }
    private Node head = null;                      // head = top of the stack
    private int size = 0;

    void push(int x) { head = new Node(x, head); size++; }   // new node in front
    int pop() {
        if (head == null) return -1;
        int x = head.data;
        head = head.next;                          // drop the old top
        size--;
        return x;
    }
    int top() { return head == null ? -1 : head.data; }
    boolean isEmpty() { return head == null; }
    int size() { return size; }
}
