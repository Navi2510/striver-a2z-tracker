class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        if (nums.empty()) return 0;
        vector<int> a = nums;
        sort(a.begin(), a.end());
        long long lastSmaller = LLONG_MIN;
        int cnt = 0, longest = 1;
        for (int x : a) {
            if (x - 1LL == lastSmaller) {                      // continues the run
                cnt++;
                lastSmaller = x;
            } else if (x != lastSmaller) {                     // new run (duplicates are skipped)
                cnt = 1;
                lastSmaller = x;
            }
            longest = max(longest, cnt);
        }
        return longest;
    }
};
