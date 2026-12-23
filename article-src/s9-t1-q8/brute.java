import java.util.*;

class MinStack {
    private Stack<int[]> st = new Stack<>();

    public void push(int val) {
        int mn = st.isEmpty() ? val : Math.min(val, st.peek()[1]);   // push: {value, ab tak ka min}
        st.push(new int[] {val, mn});
    }

    public void pop() {
        st.pop();
    }
    public int top() {
        return st.peek()[0];
    }
    public int getMin() {
        return st.peek()[1];
    }   // getMin: top ka min
}
