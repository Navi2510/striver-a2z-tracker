class Solution {
public:
    int longestSubarray(vector<int>& a, long long k) {
        int n = a.size();
        int left = 0, right = 0, maxLen = 0;
        long long sum = a[0];
        while (right < n) {
            while (left <= right && sum > k) {   // window too big: shrink from left
                sum -= a[left];
                left++;
            }
            if (sum == k) maxLen = max(maxLen, right - left + 1);
            right++;                             // grow window to the right
            if (right < n) sum += a[right];
        }
        return maxLen;
    }
};
