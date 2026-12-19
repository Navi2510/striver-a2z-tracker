class Solution {
    // substrings with at most k distinct characters
    long long atMost(const string& s, int k) {
        if (k < 0) return 0;
        int freq[26] = {0};
        int left = 0, distinct = 0;
        long long count = 0;
        for (int right = 0; right < (int) s.size(); right++) {
            if (freq[s[right] - 'a']++ == 0) distinct++;
            while (distinct > k) {                    // shrink until valid again
                if (--freq[s[left] - 'a'] == 0) distinct--;
                left++;
            }
            count += right - left + 1;                // all substrings ending at right
        }
        return count;
    }
public:
    long long countSubstr(string s, int k) {
        return atMost(s, k) - atMost(s, k - 1);       // exactly k = at most k - at most (k-1)
    }
};
