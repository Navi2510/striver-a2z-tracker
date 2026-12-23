class Solution {
    void solve(int i, int n, vector<int>& out) {
        if (i > n) return;   // Step 1: base case: 6 > 5 → stop

        out.push_back(i);   // Step 2: pehle khud print (1, 2, 3...)

        solve(i + 1, n, out);   // Step 3: phir baaki numbers agli call
    }

public:
    vector<int> printOneToN(int n) {
        vector<int> out;
        solve(1, n, out);
        return out;
    }
};
