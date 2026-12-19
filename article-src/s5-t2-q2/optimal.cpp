class Solution {
public:
    int maxDepth(string s) {
        int depth = 0, ans = 0;
        for (char c : s) {
            if (c == '(') ans = max(ans, ++depth);    // one more open bracket
            else if (c == ')') depth--;
        }
        return ans;
    }
};
