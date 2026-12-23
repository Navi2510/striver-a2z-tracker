import java.util.*;

class MinStack {
    private Stack<Long> st = new Stack<>();
    private long mini;   // current minimum

    public void push(int val) {
        long v = val;
        if (st.isEmpty()) {   // push: pehla element
            st.push(v);
            mini = v;
        } else if (v >= mini)
            st.push(v);   // normal value
        else {
            st.push(2 * v - mini);   // naya min → encoded (2v - min) push
            mini = v;
        }
    }

    public void pop() {
        long x = st.pop();
        if (x < mini) mini = 2 * mini - x;   // pop: encoded tha → purana min wapas
    }

    public int top() {
        long x = st.peek();
        return (int) (x < mini ? mini : x);   // top: encoded → asli value = mini
    }

    public int getMin() {
        return (int) mini;
    }
}
