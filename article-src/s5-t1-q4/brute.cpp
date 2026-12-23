class Solution {
public:
    string longestCommonPrefix(vector<string>& strs) {
        string prefix = strs[0];   // Step 1: pehli string = prefix

        for (int i = 1; i < (int)strs.size(); i++) {                   // Step 2: har string ke saath
            while (strs[i].compare(0, prefix.size(), prefix) != 0) {   // fit nahi hota → last char hatao
                prefix.pop_back();
            }
        }

        return prefix;   // Step 3
    }
};
