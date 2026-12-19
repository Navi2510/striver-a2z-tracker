class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        string prefix = strs[0];
        for (int i = 1; i < (int) strs.size(); i++) {
            while (strs[i].compare(0, prefix.size(), prefix) != 0) {   // shrink until it fits
                prefix.pop_back();
            }
        }
        return prefix;
    }
};
