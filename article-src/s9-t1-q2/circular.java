import java.util.*;

class ArrayQueue {
    private int[] arr;
    private int start = 0, end = 0, count = 0;     // start = front index, end = next free slot
    ArrayQueue(int capacity) { arr = new int[capacity]; }

    void push(int x) {
        if (count == arr.length) {
            System.out.println("Queue Overflow");
            return;
        }
        arr[end] = x;
        end = (end + 1) % arr.length;              // wrap around
        count++;
    }
    int pop() {
        if (count == 0) return -1;
        int x = arr[start];
        start = (start + 1) % arr.length;          // wrap around
        count--;
        return x;
    }
    int front() { return count == 0 ? -1 : arr[start]; }
    boolean isEmpty() { return count == 0; }
    int size() { return count; }
}
