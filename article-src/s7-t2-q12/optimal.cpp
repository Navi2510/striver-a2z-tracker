class Solution {
public:
    vector<string> MAP = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    void solve(int i, const string& digits, string& cur, vector<string>& ans) {
        if (i == (int)digits.size()) { ans.push_back(cur); return; }   // one letter per digit chosen
        for (char ch : MAP[digits[i] - '0']) {                 // try every letter of this key
            cur.push_back(ch);
            solve(i + 1, digits, cur, ans);
            cur.pop_back();
        }
    }
    vector<string> letterCombinations(string digits) {
        vector<string> ans;
        if (digits.empty()) return ans;                        // no digits -> no combinations
        string cur;
        solve(0, digits, cur, ans);
        return ans;
    }
};
