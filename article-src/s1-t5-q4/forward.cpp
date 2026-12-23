class Solution {
    void solve(int i, vector<int>& out) {
        if (i < 1) return;   // Step 1: base case: f(0) → stop

        out.push_back(i);   // Step 2: pehle khud print (5, 4, ...)

        solve(i - 1, out);   // Step 3: phir i-1 .. 1
    }

public:
    vector<int> printNToOne(int n) {
        vector<int> out;
        solve(n, out);
        return out;
    }
};
