class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int n = s.size(), best = 0;

        for (int i = 0; i < n; i++) {        // Step 1: har start i
            vector<bool> seen(256, false);   // s[i..j] me kaunse chars hain
            for (int j = i; j < n; j++) {
                if (seen[(unsigned char)s[j]]) break;   // Step 2: repeat → is start se aage nahi
                seen[(unsigned char)s[j]] = true;
                best = max(best, j - i + 1);   // length update
            }
        }

        return best;
    }
};
