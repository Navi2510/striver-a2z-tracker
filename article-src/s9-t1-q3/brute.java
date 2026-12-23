import java.util.*;

class MyStack {
    private Queue<Integer> q1 = new LinkedList<>(), q2 = new LinkedList<>();

    public void push(int x) {
        q2.add(x);   // Step 1: naya q2 me pehle

        while (!q1.isEmpty()) q2.add(q1.poll());   // Step 2: purane sab uske peeche

        Queue<Integer> t = q1;   // Step 3: swap → q1 ke front pe naya
        q1 = q2;
        q2 = t;
    }

    public int pop() {
        return q1.poll();
    }
    public int top() {
        return q1.peek();
    }
    public boolean empty() {
        return q1.isEmpty();
    }
}
