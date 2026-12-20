import java.util.*;

class MyQueue {
    private Stack<Integer> s1 = new Stack<>(), s2 = new Stack<>();

    public void push(int x) {
        while (!s1.isEmpty()) s2.push(s1.pop());   // move everything out
        s1.push(x);                                // x goes to the bottom
        while (!s2.isEmpty()) s1.push(s2.pop());   // put everything back on top
    }
    public int pop() { return s1.pop(); }          // oldest is on top of s1
    public int peek() { return s1.peek(); }
    public boolean empty() { return s1.isEmpty(); }
}
