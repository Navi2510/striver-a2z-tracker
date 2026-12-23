class Solution {
public:
    vector<int> findUnion(vector<int>& a, vector<int>& b) {
        set<int> st;

        for (int x : a) st.insert(x);   // Step 1: dono arrays set me → unique + sorted
        for (int x : b) st.insert(x);

        return vector<int>(st.begin(), st.end());   // Step 2: set → list
    }
};
