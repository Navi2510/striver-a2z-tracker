import java.util.*;

class LinkedQueue {
    private static class Node {
        int data;
        Node next;
        Node(int d) {
            data = d;
        }
    }

    private Node front = null, rear = null;   // front se hatao, rear pe jodo
    private int size = 0;

    void push(int x) {
        Node n = new Node(x);
        if (rear == null)
            front = rear = n;   // push: pehla element
        else {                  // rear ke baad jodo
            rear.next = n;
            rear = n;
        }

        size++;
    }

    int pop() {
        if (front == null) return -1;
        int x = front.data;
        front = front.next;               // pop: front aage
        if (front == null) rear = null;   // khaali ho gaya → rear bhi null
        size--;
        return x;
    }

    int front() {
        return front == null ? -1 : front.data;
    }
    boolean isEmpty() {
        return front == null;
    }
    int size() {
        return size;
    }
}
