class Solution {
public:
    int beautySum(string s) {
        int n = s.size(), sum = 0;
        for (int i = 0; i < n; i++) {
            int freq[26] = {0};                       // counts of s[i..j], extended one char at a time
            for (int j = i; j < n; j++) {
                freq[s[j] - 'a']++;
                int mx = 0, mn = INT_MAX;
                for (int f : freq) if (f > 0) { mx = max(mx, f); mn = min(mn, f); }
                sum += mx - mn;
            }
        }
        return sum;
    }
};
