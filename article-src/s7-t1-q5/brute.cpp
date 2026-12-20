class Solution {
public:
    void reverseStack(stack<int>& st) {
        vector<int> vals;
        while (!st.empty()) { vals.push_back(st.top()); st.pop(); }   // top first
        for (int v : vals) st.push(v);                // old top goes in first -> ends at the bottom
    }
};
