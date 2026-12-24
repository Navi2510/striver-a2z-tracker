class Solution {
public:
    bool checkValidString(string s) {
        int n = s.size();
        vector<vector<int>> dp(n + 1, vector<int>(n + 2, -1));   // (i, open) ka answer yaad
        return f(s, 0, 0, dp);
    }

    bool f(const string& s, int i, int open, vector<vector<int>>& dp) {
        // Step 1: base cases same
        if (open < 0) return false;
        if (i == (int)s.size()) return open == 0;
        if (open > (int)s.size()) return false;

        // Step 2: pehle solve hua to wahi do
        if (dp[i][open] != -1) return dp[i][open];

        // Step 3: same choices, answer save
        bool res;
        if (s[i] == '(') res = f(s, i + 1, open + 1, dp);
        else if (s[i] == ')') res = f(s, i + 1, open - 1, dp);
        else res = f(s, i + 1, open + 1, dp) || f(s, i + 1, open - 1, dp) || f(s, i + 1, open, dp);
        return dp[i][open] = res;
    }
};
