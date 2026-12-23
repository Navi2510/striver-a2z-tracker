class Solution {
public:
    int beautySum(string s) {
        int n = s.size(), sum = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start i
            int freq[26] = {0};         // is start ke counts
            for (int j = i; j < n; j++) {
                freq[s[j] - 'a']++;   // Step 2: j ka ek char jodo (fresh nahi)
                int mx = 0, mn = INT_MAX;
                for (int f : freq)
                    if (f > 0) {   // max aur min count
                        mx = max(mx, f);
                        mn = min(mn, f);
                    }

                sum += mx - mn;   // beauty jodo
            }
        }

        return sum;
    }
};
