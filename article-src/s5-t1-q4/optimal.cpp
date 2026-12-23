class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        string& first = strs[0];

        for (int col = 0; col < (int)first.size(); col++) {   // Step 1: column by column
            char c = first[col];                              // pehli string ka is column ka char
            for (int i = 1; i < (int)strs.size(); i++) {
                // Step 2: koi string chhoti ya char alag → yahin tak
                if (col >= (int)strs[i].size() || strs[i][col] != c) {
                    return first.substr(0, col);
                }
            }
        }

        return first;   // sab match
    }
};
