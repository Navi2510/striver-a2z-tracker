class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        vector<string> a = strs;
        sort(a.begin(), a.end());   // Step 1: sort
        string &first = a.front(), &last = a.back();   // pehli aur last sabse alag
        int i = 0;
        while (i < (int) first.size() && i < (int) last.size() && first[i] == last[i]) i++;   // Step 2: dono ka common hissa
        return first.substr(0, i);   // yahi sabka common
    }
};
