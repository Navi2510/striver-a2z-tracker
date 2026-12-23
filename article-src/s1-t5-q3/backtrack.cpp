class Solution {
    void solve(int i, vector<int>& out) {
        if (i < 1) return;   // Step 1: base case: f(0) → stop

        solve(i - 1, out);   // Step 2: pehle 1..i-1 print hone do

        out.push_back(i);   // Step 3: wapas aate waqt i print → 1 sabse pehle
    }

public:
    vector<int> printOneToN(int n) {
        vector<int> out;
        solve(n, out);
        return out;
    }
};
