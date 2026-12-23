class Solution {
    bool bigger(const string& a, const string& b) {
        if (a.size() != b.size()) return a.size() > b.size();   // lamba = bada
        return a > b;
    }

public:
    string largestOddNumber(string num) {
        string best = "";
        int n = num.size();

        for (int i = 0; i < n; i++) {   // Step 1: har substring num[i..j]
            for (int j = i; j < n; j++) {
                if ((num[j] - '0') % 2 == 1) {   // last digit odd → odd number
                    string cur = num.substr(i, j - i + 1);

                    if (best.empty() || bigger(cur, best)) best = cur;   // Step 2: bada mila → best
                }
            }
        }

        return best;
    }
};
