class Solution {
public:
    // push x under all current elements
    void insertAtBottom(stack<int>& st, int x) {
        if (st.empty()) { st.push(x); return; }
        int top = st.top(); st.pop();             // hold the top aside
        insertAtBottom(st, x);
        st.push(top);                             // put it back on top of x
    }
    void reverseStack(stack<int>& st) {
        if (st.empty()) return;
        int top = st.top(); st.pop();
        reverseStack(st);                         // reverse the rest
        insertAtBottom(st, top);                  // old top goes to the bottom
    }
};
