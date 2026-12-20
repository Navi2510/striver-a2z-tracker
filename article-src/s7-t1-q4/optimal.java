import java.util.*;

class Solution {
    // put x into an already sorted stack (largest on top) at the right place
    private void insertSorted(Stack<Integer> st, int x) {
        if (st.isEmpty() || st.peek() <= x) {     // x is the largest so far -> goes on top
            st.push(x);
            return;
        }
        int top = st.pop();                       // bigger element: hold it aside
        insertSorted(st, x);
        st.push(top);                             // put it back above x
    }
    public void sortStack(Stack<Integer> st) {
        if (st.isEmpty()) return;
        int top = st.pop();                       // remove one element
        sortStack(st);                            // sort the rest
        insertSorted(st, top);                    // insert it back in order
    }
}
