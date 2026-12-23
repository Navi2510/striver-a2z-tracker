class Solution {
    void solve(int i, int n, const string& name, vector<string>& out) {
        if (i > n) return;   // Step 1: base case: n baar ho gaya → stop

        out.push_back(name);   // Step 2: is call ka kaam: ek baar print

        solve(i + 1, n, name, out);   // Step 3: baaki (n - i) baar agli call karegi
    }

public:
    vector<string> printNameNTimes(string name, int n) {
        vector<string> out;
        solve(1, n, name, out);   // i = 1 se shuru
        return out;
    }
};
