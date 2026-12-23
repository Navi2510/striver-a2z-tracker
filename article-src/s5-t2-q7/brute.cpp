class Solution {
public:
    int beautySum(string s) {
        int n = s.size(), sum = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har substring (i, j)
            for (int j = i; j < n; j++) {
                int freq[26] = {0};

                for (int k = i; k <= j; k++) freq[s[k] - 'a']++;   // Step 2: s[i..j] fresh gino
                int mx = 0, mn = INT_MAX;

                for (int f : freq)

                    if (f > 0) {   // Step 3: jo letters hain unka max aur min
                        mx = max(mx, f);
                        mn = min(mn, f);
                    }

                sum += mx - mn;   // beauty jodo
            }
        }

        return sum;
    }
};
