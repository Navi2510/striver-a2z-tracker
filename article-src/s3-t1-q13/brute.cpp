class Solution {
public:
    int longestSubarray(vector<int>& a, long long k) {
        int n = a.size(), len = 0;
        for (int i = 0; i < n; i++) {         // start of subarray
            long long sum = 0;
            for (int j = i; j < n; j++) {     // end of subarray
                sum += a[j];                  // sum of a[i..j]
                if (sum == k) len = max(len, j - i + 1);
            }
        }
        return len;
    }
};
