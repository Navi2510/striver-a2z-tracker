import java.util.*;

class Solution {
    // push x under all current elements
    private void insertAtBottom(Stack<Integer> st, int x) {
        if (st.isEmpty()) { st.push(x); return; }
        int top = st.pop();                       // hold the top aside
        insertAtBottom(st, x);
        st.push(top);                             // put it back on top of x
    }
    public void reverseStack(Stack<Integer> st) {
        if (st.isEmpty()) return;
        int top = st.pop();
        reverseStack(st);                         // reverse the rest
        insertAtBottom(st, top);                  // old top goes to the bottom
    }
}
