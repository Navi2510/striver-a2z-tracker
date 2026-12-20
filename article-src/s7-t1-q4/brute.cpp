class Solution {
public:
    void sortStack(stack<int>& st) {
        vector<int> vals;
        while (!st.empty()) { vals.push_back(st.top()); st.pop(); }   // empty the stack
        sort(vals.begin(), vals.end());               // ascending
        for (int v : vals) st.push(v);                // push smallest first -> largest on top
    }
};
