class Solution {
public:
    void reverseStack(stack<int>& st) {
        vector<int> vals;
        while (!st.empty()) { vals.push_back(st.top()); st.pop(); }   // Step 1: sab pop (top pehle)
        for (int v : vals) st.push(v);   // Step 2: purana top pehle push → neeche
    }
};
