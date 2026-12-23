class Solution {
public:
    string largestOddNumber(string num) {
        for (int i = (int)num.size() - 1; i >= 0; i--) {   // Step 1: right se pehla odd digit dhoondo
            if ((num[i] - '0') % 2 == 1) {                 // odd digit mila

                return num.substr(0, i + 1);   // Step 2: 0..i sabse lamba odd prefix
            }
        }

        return "";   // koi odd digit nahi
    }
};
