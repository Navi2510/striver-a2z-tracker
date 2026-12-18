class Solution {
    void solve(int i, int n, vector<int>& out) {
        if (i > n) return;                // base case
        solve(i + 1, n, out);             // first print n .. i+1
        out.push_back(i);                 // then i, while returning
    }
public:
    vector<int> printNToOne(int n) {
        vector<int> out;
        solve(1, n, out);
        return out;
    }
};
