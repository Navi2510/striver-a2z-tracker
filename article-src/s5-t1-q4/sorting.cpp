class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        vector<string> a = strs;

        sort(a.begin(), a.end());                      // Step 1: sort
        string &first = a.front(), &last = a.back();   // pehli aur last sabse alag
        int i = 0;

        // Step 2: dono ka common hissa
        while (i < (int)first.size() && i < (int)last.size() && first[i] == last[i]) i++;
        return first.substr(0, i);   // yahi sabka common
    }
};
