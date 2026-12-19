class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        vector<string> a = strs;
        sort(a.begin(), a.end());                     // lexicographic order
        string &first = a.front(), &last = a.back();
        int i = 0;
        while (i < (int) first.size() && i < (int) last.size() && first[i] == last[i]) i++;
        return first.substr(0, i);                    // common to the extremes = common to all
    }
};
