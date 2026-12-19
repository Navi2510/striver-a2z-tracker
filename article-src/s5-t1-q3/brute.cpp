class Solution {
    // is a bigger than b as numbers? (both without leading zeros)
    bool bigger(const string& a, const string& b) {
        if (a.size() != b.size()) return a.size() > b.size();
        return a > b;
    }
public:
    string largestOddNumber(string num) {
        string best = "";
        int n = num.size();
        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                if ((num[j] - '0') % 2 == 1) {               // substring num[i..j] is odd
                    string cur = num.substr(i, j - i + 1);
                    if (best.empty() || bigger(cur, best)) best = cur;
                }
            }
        }
        return best;
    }
};
