import java.util.*;

class Solution {
    private void insertAtBottom(Stack<Integer> st, int x) {
        if (st.isEmpty()) {   // insertAtBottom: khaali → x sabse neeche
            st.push(x);
            return;
        }

        int top = st.pop();      // top side me
        insertAtBottom(st, x);   // x ko neeche
        st.push(top);            // top wapas
    }

    public void reverseStack(Stack<Integer> st) {
        if (st.isEmpty()) return;   // Step 1: base case
        int top = st.pop();

        reverseStack(st);   // Step 2: top nikaal ke baaki reverse

        insertAtBottom(st, top);   // Step 3: purana top neeche
    }
}
