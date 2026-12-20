import java.util.*;

class MyStack {
    private Queue<Integer> q1 = new LinkedList<>(), q2 = new LinkedList<>();

    public void push(int x) {
        q2.add(x);                                 // newest goes first in q2
        while (!q1.isEmpty()) q2.add(q1.poll());   // then all the older ones
        Queue<Integer> t = q1; q1 = q2; q2 = t;    // q1 now has the newest at its front
    }
    public int pop() { return q1.poll(); }
    public int top() { return q1.peek(); }
    public boolean empty() { return q1.isEmpty(); }
}
