class Solution {
public:
    bool isIsomorphic(string s, string t) {
        int lastS[256] = {0}, lastT[256] = {0};       // last position (+1) of each char
        for (int i = 0; i < (int) s.size(); i++) {
            unsigned char a = s[i], b = t[i];
            if (lastS[a] != lastT[b]) return false;   // their histories differ
            lastS[a] = i + 1;                         // +1 so that 0 means "never seen"
            lastT[b] = i + 1;
        }
        return true;
    }
};
