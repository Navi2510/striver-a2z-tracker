class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.size() != t.size()) return false;   // length alag → anagram nahi

        sort(s.begin(), s.end());   // Step 1: dono sort
        sort(t.begin(), t.end());

        return s == t;   // Step 2: sorted same → anagram
    }
};
