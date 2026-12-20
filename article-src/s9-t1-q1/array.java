import java.util.*;

class ArrayStack {
    private int[] arr;
    private int top = -1;                          // index of the top element, -1 = empty
    ArrayStack(int capacity) { arr = new int[capacity]; }

    void push(int x) {
        if (top == arr.length - 1) {               // full -> overflow
            System.out.println("Stack Overflow");
            return;
        }
        arr[++top] = x;                            // move top up, then store
    }
    int pop() {
        if (top == -1) return -1;                  // underflow
        return arr[top--];                         // read, then move top down
    }
    int top() { return top == -1 ? -1 : arr[top]; }
    boolean isEmpty() { return top == -1; }
    int size() { return top + 1; }
}
