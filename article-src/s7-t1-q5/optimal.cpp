class Solution {
public:
    void insertAtBottom(stack<int>& st, int x) {
        if (st.empty()) { st.push(x); return; }   // insertAtBottom: khaali → x sabse neeche
        int top = st.top(); st.pop();   // top side me
        insertAtBottom(st, x);   // x ko neeche
        st.push(top);   // top wapas
    }
    void reverseStack(stack<int>& st) {
        if (st.empty()) return;   // Step 1: base case
        int top = st.top(); st.pop();
        reverseStack(st);   // Step 2: top nikaal ke baaki reverse
        insertAtBottom(st, top);   // Step 3: purana top neeche
    }
};
