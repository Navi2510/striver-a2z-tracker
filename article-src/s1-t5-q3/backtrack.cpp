class Solution {
    void solve(int i, vector<int>& out) {
        if (i < 1) return;                // base case
        solve(i - 1, out);                // first print 1..i-1
        out.push_back(i);                 // then i, while returning
    }
public:
    vector<int> printOneToN(int n) {
        vector<int> out;
        solve(n, out);
        return out;
    }
};
