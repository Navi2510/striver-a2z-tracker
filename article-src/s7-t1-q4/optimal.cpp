class Solution {
public:
    void insertSorted(stack<int>& st, int x) {
        if (st.empty() || st.top() <= x) {   // insert: khaali ya top chhota → x upar
            st.push(x);
            return;
        }

        int top = st.top();   // bada top side me rakho
        st.pop();
        insertSorted(st, x);   // x ko neeche lagao
        st.push(top);          // top wapas x ke upar
    }

    void sortStack(stack<int>& st) {
        if (st.empty()) return;   // Step 1: base case: khaali
        int top = st.top();
        st.pop();

        sortStack(st);   // Step 2: ek element nikaal ke baaki sort

        insertSorted(st, top);   // Step 3: use order me wapas
    }
};
