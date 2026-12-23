import java.util.*;

class MyQueue {
    private Stack<Integer> in = new Stack<>(), out = new Stack<>();

    public void push(int x) {
        in.push(x);
    }   // push: bas in me, O(1)
    private void shift() {
        if (out.isEmpty())                              // shift: out khaali ho tabhi
            while (!in.isEmpty()) out.push(in.pop());   // in ko out me udelo → order ulta → purana upar
    }

    public int pop() {   // pop/peek se pehle shift
        shift();
        return out.pop();
    }

    public int peek() {
        shift();
        return out.peek();
    }

    public boolean empty() {
        return in.isEmpty() && out.isEmpty();
    }
}
