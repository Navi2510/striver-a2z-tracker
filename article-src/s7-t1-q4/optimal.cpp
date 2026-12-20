class Solution {
public:
    // put x into an already sorted stack (largest on top) at the right place
    void insertSorted(stack<int>& st, int x) {
        if (st.empty() || st.top() <= x) {        // x is the largest so far -> goes on top
            st.push(x);
            return;
        }
        int top = st.top(); st.pop();             // bigger element: hold it aside
        insertSorted(st, x);
        st.push(top);                             // put it back above x
    }
    void sortStack(stack<int>& st) {
        if (st.empty()) return;
        int top = st.top(); st.pop();             // remove one element
        sortStack(st);                            // sort the rest
        insertSorted(st, top);                    // insert it back in order
    }
};
