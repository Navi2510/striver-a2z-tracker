class Solution {
public:
    long long countSubstr(string s, int k) {
        int n = s.size();
        long long count = 0;
        for (int i = 0; i < n; i++) {
            int freq[26] = {0};
            int distinct = 0;
            for (int j = i; j < n; j++) {             // grow substring s[i..j]
                if (freq[s[j] - 'a']++ == 0) distinct++;
                if (distinct == k) count++;
                else if (distinct > k) break;         // only grows from here
            }
        }
        return count;
    }
};
