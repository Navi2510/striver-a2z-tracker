import java.util.*;

class MyStack {
    private Queue<Integer> q = new LinkedList<>();

    public void push(int x) {
        q.add(x);   // Step 1: x peeche

        for (int i = 0; i < q.size() - 1; i++) q.add(q.poll());   // Step 2: baaki sab rotate → x front pe
    }

    public int pop() {
        return q.poll();
    }
    public int top() {
        return q.peek();
    }
    public boolean empty() {
        return q.isEmpty();
    }
}
