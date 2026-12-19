class Solution {
public:
    string largestOddNumber(string num) {
        for (int i = (int) num.size() - 1; i >= 0; i--) {
            if ((num[i] - '0') % 2 == 1) {
                return num.substr(0, i + 1);          // longest prefix ending in an odd digit
            }
        }
        return "";
    }
};
