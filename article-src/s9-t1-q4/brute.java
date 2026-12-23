import java.util.*;

class MyQueue {
    private Stack<Integer> s1 = new Stack<>(), s2 = new Stack<>();

    public void push(int x) {
        while (!s1.isEmpty()) s2.push(s1.pop());   // Step 1: sab s2 me

        s1.push(x);   // Step 2: x sabse neeche

        while (!s2.isEmpty()) s1.push(s2.pop());   // Step 3: sab wapas upar → purana top pe
    }

    public int pop() {
        return s1.pop();
    }
    public int peek() {
        return s1.peek();
    }
    public boolean empty() {
        return s1.isEmpty();
    }
}
