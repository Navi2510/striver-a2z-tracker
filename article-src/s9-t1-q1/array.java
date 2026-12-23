import java.util.*;

class ArrayStack {
    private int[] arr;
    private int top = -1;   // top ka index, -1 = khaali
    ArrayStack(int capacity) {
        arr = new int[capacity];
    }

    void push(int x) {
        if (top == arr.length - 1) {   // push: full → overflow
            System.out.println("Stack Overflow");
            return;
        }

        arr[++top] = x;   // top upar, phir rakho: [5] → [5,8]
    }

    int pop() {
        if (top == -1) return -1;   // pop: khaali → -1
        return arr[top--];          // padho, phir top neeche
    }

    int top() {
        return top == -1 ? -1 : arr[top];
    }
    boolean isEmpty() {
        return top == -1;
    }
    int size() {
        return top + 1;
    }
}
