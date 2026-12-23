class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.size() != t.size()) return false;   // Step 1: length alag → false
        int freq[26] = {0};                       // 26 letters ka count
        for (int i = 0; i < (int)s.size(); i++) {
            freq[s[i] - 'a']++;   // Step 2: s ka letter +1
            freq[t[i] - 'a']--;   // t ka letter -1
        }

        for (int f : freq)

            if (f != 0) return false;   // Step 3: koi count 0 nahi → anagram nahi
        return true;
    }
};
