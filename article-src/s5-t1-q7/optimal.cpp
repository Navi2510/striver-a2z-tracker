class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.size() != t.size()) return false;
        int freq[26] = {0};
        for (int i = 0; i < (int) s.size(); i++) {
            freq[s[i] - 'a']++;                       // s adds
            freq[t[i] - 'a']--;                       // t removes
        }
        for (int f : freq) if (f != 0) return false;
        return true;
    }
};
