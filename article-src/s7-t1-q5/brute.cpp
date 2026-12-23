class Solution {
public:
    void reverseStack(stack<int>& st) {
        vector<int> vals;

        while (!st.empty()) {   // Step 1: sab pop (top pehle)
            vals.push_back(st.top());
            st.pop();
        }

        for (int v : vals) st.push(v);   // Step 2: purana top pehle push → neeche
    }
};
