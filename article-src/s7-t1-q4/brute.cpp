class Solution {
public:
    void sortStack(stack<int>& st) {
        vector<int> vals;

        while (!st.empty()) {   // Step 1: sab list me
            vals.push_back(st.top());
            st.pop();
        }

        sort(vals.begin(), vals.end());   // Step 2: sort

        for (int v : vals) st.push(v);   // Step 3: chhota pehle push → bada upar
    }
};
