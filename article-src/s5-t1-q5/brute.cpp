class Solution {
public:
    bool isIsomorphic(string s, string t) {
        int n = s.size();
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                bool sameS = s[i] == s[j];
                bool sameT = t[i] == t[j];
                if (sameS != sameT) return false;     // equal in one string but not the other
            }
        }
        return true;
    }
};
