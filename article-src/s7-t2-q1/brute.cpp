class Solution {
public:
    vector<string> generateBinaryStrings(int n) {
        vector<string> ans;
        for (int mask = 0; mask < (1 << n); mask++) {          // every binary string of length n
            string s;
            for (int b = n - 1; b >= 0; b--) s += (mask >> b & 1) ? '1' : '0';
            if (s.find("11") == string::npos) ans.push_back(s);   // keep only valid ones
        }
        return ans;
    }
};
