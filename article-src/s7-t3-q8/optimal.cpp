class Solution {
public:
    // value = result so far, last = the last term (needed to undo it for '*')
    void solve(int i, const string& num, int target, string expr, long long value, long long last, vector<string>& ans) {
        if (i == (int)num.size()) {
            if (value == target) ans.push_back(expr);
            return;
        }
        for (int j = i; j < (int)num.size(); j++) {
            if (j > i && num[i] == '0') break;                 // no numbers with a leading zero
            string part = num.substr(i, j - i + 1);
            long long cur = stoll(part);
            if (i == 0) {
                solve(j + 1, num, target, part, cur, cur, ans);   // first number: no operator before it
            } else {
                solve(j + 1, num, target, expr + "+" + part, value + cur, cur, ans);
                solve(j + 1, num, target, expr + "-" + part, value - cur, -cur, ans);
                solve(j + 1, num, target, expr + "*" + part, value - last + last * cur, last * cur, ans);
            }
        }
    }
    vector<string> addOperators(string num, int target) {
        vector<string> ans;
        solve(0, num, target, "", 0, 0, ans);
        return ans;
    }
};
