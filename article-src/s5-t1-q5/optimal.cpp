class Solution {
public:
    bool isIsomorphic(string s, string t) {
        int lastS[256] = {0}, lastT[256] = {0};   // har char ki last position (+1), 0 = kabhi nahi dikha

        for (int i = 0; i < (int)s.size(); i++) {   // Step 1: dono saath chalo
            unsigned char a = s[i], b = t[i];

            if (lastS[a] != lastT[b]) return false;   // Step 2: history alag → pattern alag

            lastS[a] = i + 1;   // Step 3: dono ki last position update
            lastT[b] = i + 1;
        }

        return true;
    }
};
