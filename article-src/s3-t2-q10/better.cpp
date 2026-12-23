class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        if (nums.empty()) return 0;
        vector<int> a = nums;

        sort(a.begin(), a.end());   // Step 1: sort: [1,2,3,4,100,200]
        long long lastSmaller = LLONG_MIN;
        int cnt = 0, longest = 1;
        for (int x : a) {
            if (x - 1LL == lastSmaller) {   // Step 2: pichhle ka +1 → run aage
                cnt++;
                lastSmaller = x;
            } else if (x != lastSmaller) {   // naya run (duplicate skip)
                cnt = 1;
                lastSmaller = x;
            }

            longest = max(longest, cnt);   // best update
        }

        return longest;
    }
};
