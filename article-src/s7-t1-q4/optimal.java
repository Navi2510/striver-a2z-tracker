import java.util.*;

class Solution {
    private void insertSorted(Stack<Integer> st, int x) {
        if (st.isEmpty() || st.peek() <= x) {   // insert: khaali ya top chhota → x upar
            st.push(x);
            return;
        }

        int top = st.pop();    // bada top side me rakho
        insertSorted(st, x);   // x ko neeche lagao
        st.push(top);          // top wapas x ke upar
    }

    public void sortStack(Stack<Integer> st) {
        if (st.isEmpty()) return;   // Step 1: base case: khaali
        int top = st.pop();

        sortStack(st);   // Step 2: ek element nikaal ke baaki sort

        insertSorted(st, top);   // Step 3: use order me wapas
    }
}
