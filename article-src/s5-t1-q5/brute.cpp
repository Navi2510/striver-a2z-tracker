class Solution {
public:
    bool isIsomorphic(string s, string t) {
        int n = s.size();

        for (int i = 0; i < n; i++) {   // Step 1: har pair (i, j)
            for (int j = i + 1; j < n; j++) {
                bool sameS = s[i] == s[j];   // s me equal?
                bool sameT = t[i] == t[j];   // t me equal?

                if (sameS != sameT) return false;   // Step 2: ek me equal, dusre me nahi → false
            }
        }

        return true;
    }
};
