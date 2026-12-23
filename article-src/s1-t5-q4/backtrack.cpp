class Solution {
    void solve(int i, int n, vector<int>& out) {
        if (i > n) return;   // Step 1: base case: f(6) → stop

        solve(i + 1, n, out);   // Step 2: pehle n .. i+1 print hone do

        out.push_back(i);   // Step 3: wapas aate waqt i → 5 sabse pehle
    }

public:
    vector<int> printNToOne(int n) {
        vector<int> out;
        solve(1, n, out);
        return out;
    }
};
