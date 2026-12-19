class Solution {
public:
    int beautySum(string s) {
        int n = s.size(), sum = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                int freq[26] = {0};
                for (int k = i; k <= j; k++) freq[s[k] - 'a']++;   // recount s[i..j]
                int mx = 0, mn = INT_MAX;
                for (int f : freq) if (f > 0) { mx = max(mx, f); mn = min(mn, f); }
                sum += mx - mn;
            }
        }
        return sum;
    }
};
