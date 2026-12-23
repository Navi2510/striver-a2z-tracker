import java.util.*;

class LinkedStack {
    private static class Node {
        int data;
        Node next;
        Node(int d, Node n) {
            data = d;
            next = n;
        }
    }

    private Node head = null;   // head = stack ka top
    private int size = 0;

    void push(int x) {   // push: naya node aage, wahi top
        head = new Node(x, head);
        size++;
    }

    int pop() {
        if (head == null) return -1;   // pop: khaali → -1
        int x = head.data;
        head = head.next;   // purana top hatao
        size--;
        return x;
    }

    int top() {
        return head == null ? -1 : head.data;
    }
    boolean isEmpty() {
        return head == null;
    }
    int size() {
        return size;
    }
}
