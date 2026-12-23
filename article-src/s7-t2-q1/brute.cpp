class Solution {
public:
    vector<string> generateBinaryStrings(int n) {
        vector<string> ans;

        for (int mask = 0; mask < (1 << n); mask++) {   // Step 1: saari 2^n strings
            string s;
            // mask ko bits me
            for (int b = n - 1; b >= 0; b--) s += (mask >> b & 1) ? '1' : '0';

            if (s.find("11") == string::npos) ans.push_back(s);   // Step 2: "11" na ho to rakho
        }

        return ans;
    }
};
