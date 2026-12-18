class Solution {
public:
    vector<int> findUnion(vector<int>& a, vector<int>& b) {
        set<int> st;                      // unique + sorted
        for (int x : a) st.insert(x);
        for (int x : b) st.insert(x);
        return vector<int>(st.begin(), st.end());
    }
};
