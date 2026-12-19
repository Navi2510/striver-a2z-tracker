class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        string& first = strs[0];
        for (int col = 0; col < (int) first.size(); col++) {
            char c = first[col];
            for (int i = 1; i < (int) strs.size(); i++) {
                if (col >= (int) strs[i].size() || strs[i][col] != c) {
                    return first.substr(0, col);      // column col breaks the match
                }
            }
        }
        return first;
    }
};
