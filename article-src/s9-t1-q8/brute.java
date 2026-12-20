import java.util.*;

class MinStack {
    private Stack<int[]> st = new Stack<>();       // {value, min of everything up to here}

    public void push(int val) {
        int mn = st.isEmpty() ? val : Math.min(val, st.peek()[1]);
        st.push(new int[]{val, mn});
    }
    public void pop() { st.pop(); }
    public int top() { return st.peek()[0]; }
    public int getMin() { return st.peek()[1]; }
}
