class Solution {
    void solve(int i, int n, vector<int>& out) {
        if (i > n) return;                // base case
        out.push_back(i);                 // print i first
        solve(i + 1, n, out);             // then the rest
    }
public:
    vector<int> printOneToN(int n) {
        vector<int> out;
        solve(1, n, out);
        return out;
    }
};
