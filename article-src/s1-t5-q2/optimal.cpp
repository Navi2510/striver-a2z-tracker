class Solution {
    void solve(int i, int n, const string& name, vector<string>& out) {
        if (i > n) return;                // base case: printed n times
        out.push_back(name);              // "print"
        solve(i + 1, n, name, out);       // ask for the rest
    }
public:
    vector<string> printNameNTimes(string name, int n) {
        vector<string> out;
        solve(1, n, name, out);
        return out;
    }
};
