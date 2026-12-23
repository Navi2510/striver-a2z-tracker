class Solution {
public:
    void solve(int i, const string& num, int target, string expr, long long value, long long last, vector<string>& ans) {
        if (i == (int)num.size()) {   // base case: saare digits use → value target? save
            if (value == target) ans.push_back(expr);
            return;
        }

        for (int j = i; j < (int)num.size(); j++) {   // Step 1: agla number num[i..j]
            if (j > i && num[i] == '0') break;        // leading zero wala number nahi
            string part = num.substr(i, j - i + 1);
            long long cur = stoll(part);
            if (i == 0) {   // pehla number: operator nahi
                solve(j + 1, num, target, part, cur, cur, ans);
            } else {
                // Step 2: + → value + cur, last = cur
                solve(j + 1, num, target, expr + "+" + part, value + cur, cur, ans);
                // - → last = -cur
                solve(j + 1, num, target, expr + "-" + part, value - cur, -cur, ans);
                // * → pichhla term hatao, last*cur jodo (precedence)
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
