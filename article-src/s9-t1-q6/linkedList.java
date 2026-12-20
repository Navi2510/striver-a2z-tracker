import java.util.*;

class LinkedQueue {
    private static class Node {
        int data; Node next;
        Node(int d) { data = d; }
    }
    private Node front = null, rear = null;        // remove at front, add at rear
    private int size = 0;

    void push(int x) {
        Node n = new Node(x);
        if (rear == null) front = rear = n;        // first element
        else { rear.next = n; rear = n; }
        size++;
    }
    int pop() {
        if (front == null) return -1;
        int x = front.data;
        front = front.next;
        if (front == null) rear = null;            // queue became empty
        size--;
        return x;
    }
    int front() { return front == null ? -1 : front.data; }
    boolean isEmpty() { return front == null; }
    int size() { return size; }
}
