class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> st(nums.begin(), nums.end());   // Step 1: sab set me
        int longest = 0;
        for (int x : st) {
            if (!st.count(x - 1)) {   // Step 2: x-1 nahi → x run ka start (1)
                int cur = x, cnt = 1;

                while (st.count(cur + 1)) {   // Step 3: 2, 3, 4 hai → run badhao
                    cur++;
                    cnt++;
                }

                longest = max(longest, cnt);   // best update
            }
        }

        return longest;
    }
};
