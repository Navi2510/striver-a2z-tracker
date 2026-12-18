class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> st(nums.begin(), nums.end());
        int longest = 0;
        for (int x : st) {
            if (!st.count(x - 1)) {                            // x starts a run
                int cur = x, cnt = 1;
                while (st.count(cur + 1)) {
                    cur++;
                    cnt++;
                }
                longest = max(longest, cnt);
            }
        }
        return longest;
    }
};
