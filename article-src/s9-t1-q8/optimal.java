import java.util.*;

class MinStack {
    private Stack<Long> st = new Stack<>();
    private long mini;                             // current minimum

    public void push(int val) {
        long v = val;
        if (st.isEmpty()) { st.push(v); mini = v; }
        else if (v >= mini) st.push(v);            // normal value
        else {
            st.push(2 * v - mini);                 // encoded: smaller than the new min
            mini = v;
        }
    }
    public void pop() {
        long x = st.pop();
        if (x < mini) mini = 2 * mini - x;         // encoded -> restore the previous min
    }
    public int top() {
        long x = st.peek();
        return (int) (x < mini ? mini : x);        // encoded top means the real value is mini
    }
    public int getMin() { return (int) mini; }
}
