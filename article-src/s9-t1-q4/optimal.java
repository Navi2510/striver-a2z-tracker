import java.util.*;

class MyQueue {
    private Stack<Integer> in = new Stack<>(), out = new Stack<>();

    public void push(int x) { in.push(x); }        // O(1)
    private void shift() {
        if (out.isEmpty())                         // refill only when out is empty
            while (!in.isEmpty()) out.push(in.pop());
    }
    public int pop() { shift(); return out.pop(); }
    public int peek() { shift(); return out.peek(); }
    public boolean empty() { return in.isEmpty() && out.isEmpty(); }
}
