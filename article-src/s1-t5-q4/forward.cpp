class Solution {
    void solve(int i, vector<int>& out) {
        if (i < 1) return;                // base case
        out.push_back(i);                 // print i first
        solve(i - 1, out);                // then i-1 .. 1
    }
public:
    vector<int> printNToOne(int n) {
        vector<int> out;
        solve(n, out);
        return out;
    }
};
